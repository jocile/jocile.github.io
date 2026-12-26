"""Lê, mostra e edita um desenho existente pela CLI do plugin Excalidraw.

Precisa do Obsidian aberto, com a CLI ligada. Uso:
    python editar_desenho.py ler    "content/notas/X/Mapa.excalidraw.md"
    python editar_desenho.py imagem "content/notas/X/Mapa.excalidraw.md" saida.png
    python editar_desenho.py editar "content/notas/X/Mapa.excalidraw.md" operacoes.json pasta-da-copia

Saída: 0 = certo; 1 = erro, nada foi confirmado; 2 = salvou, mas o desenho pede ajuste.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

CLI = "obsidian-excalidraw-plugin"
FORMAS = ("rectangle", "ellipse", "diamond")


class ErroCli(RuntimeError):
    def __init__(self, mensagem, codigo=""):
        super().__init__(mensagem)
        self.codigo = codigo


def executavel() -> str:
    """No Git Bash, o atalho `obsidian` devolve vazio quando recebe parâmetros; o .com funciona."""
    instalado = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/Obsidian/Obsidian.com"
    return str(instalado) if instalado.is_file() else "obsidian"


def chamar(cofre: Path, comando: str, **campos) -> dict:
    pedido = json.dumps({"apiVersion": 1, **campos}, ensure_ascii=False)
    linha = [executavel(), f"vault={cofre.name}", f"{CLI}:{comando}", f"json={pedido}"]
    try:
        saida = subprocess.run(linha, capture_output=True, timeout=40, cwd=cofre).stdout.decode("utf-8", "replace")
        resposta = json.loads(saida)
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as erro:
        raise ErroCli(
            f"A CLI não respondeu a '{comando}'. O Obsidian está aberto e a CLI do Excalidraw, ligada?"
        ) from erro
    if not resposta.get("ok"):
        erro = resposta.get("error") or {}
        raise ErroCli(f"{comando}: {erro.get('message', resposta)} {erro.get('recovery', '')}", erro.get("code", ""))
    return resposta


def localizar(desenho: Path) -> tuple[Path, str]:
    """Devolve a raiz do vault e o caminho do desenho dentro dele."""
    desenho = desenho.resolve()
    if not desenho.is_file():
        raise ErroCli(f"O desenho não existe: {desenho}")
    for pasta in desenho.parents:
        if (pasta / ".obsidian").is_dir():
            return pasta, desenho.relative_to(pasta).as_posix()
    raise ErroCli(f"O desenho não está em um vault do Obsidian: {desenho}")


def ler(cofre: Path, caminho: str) -> tuple[str, list[dict]]:
    """Lê a versão aberta no Obsidian; abre uma aba só se ainda não houver."""
    elementos, extra = [], {}
    while True:
        campos = {"path": caminho, "source": "live", "detail": "elements", "limit": 200, **extra}
        try:
            dados = chamar(cofre, "read", **campos)["data"]
        except ErroCli as erro:
            if erro.codigo != "NOT_READY" or extra:
                raise
            chamar(cofre, "open", path=caminho)
            dados = chamar(cofre, "read", **campos)["data"]
        elementos += dados["elements"]
        if len(elementos) >= dados["total"] or not dados["elements"]:
            return dados["revision"], elementos
        extra = {"offset": len(elementos), "revision": dados["revision"]}


def rotulos(elementos: list[dict]) -> dict[str, str]:
    """Texto que identifica cada forma: o que está preso nela ou o primeiro do grupo."""
    nomes = {}
    for forma in (e for e in elementos if e["type"] in FORMAS):
        for t in (e for e in elementos if e["type"] == "text"):
            mesmo_grupo = forma["groupIds"] and forma["groupIds"] == t["groupIds"]
            if t.get("containerId") == forma["id"] or mesmo_grupo:
                nomes[forma["id"]] = " ".join(t["text"].split())
                break
    return nomes


def problemas(elementos: list[dict]) -> dict[tuple, str]:
    """Formas que se cobrem e textos soltos que saem da forma do próprio grupo."""
    achados, nomes = {}, rotulos(elementos)
    formas = [e for e in elementos if e["type"] in FORMAS]

    def nome(e):
        return f"'{nomes.get(e['id'], e['id'])}'"

    for i, a in enumerate(formas):
        for b in formas[i + 1 :]:
            largura = min(a["x"] + a["width"], b["x"] + b["width"]) - max(a["x"], b["x"])
            altura = min(a["y"] + a["height"], b["y"] + b["height"]) - max(a["y"], b["y"])
            if largura > 1 and altura > 1:
                achados[tuple(sorted((a["id"], b["id"])))] = f"{nome(a)} e {nome(b)} se cobrem"
    for t in (e for e in elementos if e["type"] == "text" and not e.get("containerId") and e["groupIds"]):
        for f in (f for f in formas if f["groupIds"] == t["groupIds"]):
            fora = (
                t["x"] < f["x"] - 1
                or t["y"] < f["y"] - 1
                or t["x"] + t["width"] > f["x"] + f["width"] + 1
                or t["y"] + t["height"] > f["y"] + f["height"] + 1
            )
            if fora:
                achados[(t["id"], f["id"])] = f"o texto '{' '.join(t['text'].split())}' sai da caixa {nome(f)}"
    return achados


def editar(desenho: Path, operacoes: list[dict], pasta_copia: Path) -> int:
    cofre, caminho = localizar(desenho)
    revisao, antes = ler(cofre, caminho)

    pasta_copia.mkdir(parents=True, exist_ok=True)
    copia = pasta_copia / f"{desenho.name.removesuffix('.excalidraw.md')} {time.strftime('%Y-%m-%d %H%M%S')}.excalidraw.md"
    if copia.exists():
        raise ErroCli(f"A cópia já existe: {copia}")
    shutil.copy2(desenho, copia)
    print(f"Cópia: {copia}")

    resposta = chamar(
        cofre,
        "apply",
        path=caminho,
        requestId=f"skill-{uuid.uuid4().hex[:12]}",
        expectedRevision=revisao,
        operations=operacoes,
    )
    if resposta.get("persistence") != "saved":
        raise ErroCli(f"A edição foi aplicada, mas o Obsidian não confirmou que salvou: {resposta.get('persistence')}")

    _, depois = ler(cofre, caminho)
    avisos = []
    apagados = {o.get("id") for o in operacoes if o.get("op") == "delete"}
    nomes = rotulos(antes)
    sumiram = {e["id"] for e in antes} - {e["id"] for e in depois}
    # apagar uma caixa leva junto o texto preso nela
    esperados = apagados | {e["id"] for e in antes if e.get("containerId") in apagados}
    for id_ in sorted(sumiram - esperados):
        avisos.append(f"sumiu sem ser pedido: {nomes.get(id_, id_)}")
    ja_havia = problemas(antes)
    avisos += [texto for chave, texto in problemas(depois).items() if chave not in ja_havia]

    print(f"Salvo: {len(antes)} -> {len(depois)} elementos")
    for aviso in avisos:
        print(f"Aviso: {aviso}", file=sys.stderr)
    return 2 if avisos else 0


def mostrar(desenho: Path) -> int:
    cofre, caminho = localizar(desenho)
    _, elementos = ler(cofre, caminho)
    por_id = {e["id"]: e for e in elementos}
    for t in (e for e in elementos if e["type"] == "text"):
        dono = por_id.get(t.get("containerId"))
        if not dono and t["groupIds"]:
            dono = next((e for e in elementos if e["type"] in FORMAS and e["groupIds"] == t["groupIds"]), None)
        caixa = "sem caixa"
        if dono:
            caixa = f"caixa={dono['id']} {dono['width']:.0f}x{dono['height']:.0f} fundo={dono['backgroundColor']}"
        print(f"texto={t['id']} {caixa} | {json.dumps(t.get('originalText') or t['text'], ensure_ascii=False)}")
    return 0


def exportar(desenho: Path, saida: Path, tema: str) -> int:
    cofre, caminho = localizar(desenho)
    if saida.suffix != ".png":
        raise ErroCli("A imagem precisa terminar em .png")
    # a CLI só grava dentro do vault; o arquivo sai de lá em seguida
    provisorio = desenho.resolve().parent / f"zz-{uuid.uuid4().hex[:8]}.png"
    try:
        chamar(
            cofre,
            "export",
            path=caminho,
            source="disk",
            requestId=f"skill-{uuid.uuid4().hex[:12]}",
            out=provisorio.relative_to(cofre).as_posix(),
            theme=tema,
            maxWidth=1000,
        )
        saida.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(provisorio, saida)
    finally:
        provisorio.unlink(missing_ok=True)
    print(f"Imagem: {saida}")
    return 0


def main(argumentos=None) -> int:
    parser = argparse.ArgumentParser(description="Lê, mostra e edita um desenho pela CLI do Excalidraw.")
    acoes = parser.add_subparsers(dest="acao", required=True)
    for acao in ("ler", "imagem", "editar"):
        acoes.add_parser(acao).add_argument("desenho", type=Path)
    acoes.choices["imagem"].add_argument("saida", type=Path)
    acoes.choices["imagem"].add_argument("--tema", choices=("light", "dark"), default="light")
    acoes.choices["editar"].add_argument("operacoes", type=Path, help="arquivo JSON com a lista de operações")
    acoes.choices["editar"].add_argument("copia", type=Path, help="pasta, fora do repositório, para a cópia")
    args = parser.parse_args(argumentos)
    try:
        if args.acao == "ler":
            return mostrar(args.desenho)
        if args.acao == "imagem":
            return exportar(args.desenho, args.saida, args.tema)
        operacoes = json.loads(args.operacoes.read_text(encoding="utf-8"))
        if not isinstance(operacoes, list) or not operacoes:
            raise ErroCli("O arquivo de operações precisa ser uma lista JSON com pelo menos um item.")
        return editar(args.desenho, operacoes, args.copia)
    except (ErroCli, OSError, json.JSONDecodeError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    for fluxo in (sys.stdout, sys.stderr):
        fluxo.reconfigure(encoding="utf-8")
    sys.exit(main())
