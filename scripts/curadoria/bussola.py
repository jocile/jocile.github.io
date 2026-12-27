"""Bússola das notas: confere a seção "Conexões" e copia as ligações para as propriedades do K-Plex.

Uso: python -X utf8 scripts/curadoria/bussola.py NOTA_OU_PASTA... [--gravar] [--conteudo content]
O texto manda: ⬆️ vira Parent, ⬅️ Friend, ➡️ Challenger e ⬇️ Child. Sem --gravar, só mostra o que mudaria.
Saída 1 se houver link sem nota, link para rascunho em nota publicada ou ligação sem motivo.
Nota sem seta em "Conexões" é só avisada: as propriedades dela não mudam.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LADOS = {"⬆": "Parent", "⬅": "Friend", "➡": "Challenger", "⬇": "Child"}
FORA = {"private", "gemini-scribe", ".obsidian", ".trash"}
RASCUNHOS = "private/claude/curadoria/rascunhos"
FRONTMATTER = re.compile(r"\A---\n(.*?\n)---\n", re.S)
LINK = re.compile(r"\[\[([^\]|#]+)[^\]]*\]\]")
PROPRIEDADES = re.compile(rf"^(?:{'|'.join(LADOS.values())}):[^\n]*\n(?:[ \t]+[^\n]*\n|- [^\n]*\n)*", re.M)


def nome(link: str) -> str:
    return re.sub(r"\.md$", "", link.strip().split("/")[-1]).lower()


def secao(texto: str) -> str:
    sem_codigo = re.sub(r"^```.*?^```|%%.*?%%", "", texto, flags=re.S | re.M)  # nem comentário do Obsidian
    m = re.search(r"^## Conexões[^\n]*\n(.*?)(?=^## |\Z)", sem_codigo, re.S | re.M)
    return m.group(1) if m else ""


def ligacoes(texto: str) -> dict[str, list[str]]:
    """{propriedade: [alvo do link, ...]}, na ordem do texto."""
    achadas: dict[str, list[str]] = {}
    for linha in secao(texto).splitlines():
        if (m := re.match(r"- ([⬆⬅➡⬇])", linha)) and (alvos := [a.strip() for a in LINK.findall(linha)]):
            achadas.setdefault(LADOS[m.group(1)], []).extend(alvos)
    return achadas


def sem_motivo(texto: str) -> list[str]:
    """Linhas da bússola em que, tirados o rótulo e os links, sobram menos de 3 palavras."""
    ruins = []
    for linha in secao(texto).splitlines():
        if re.match(r"- [⬆⬅➡⬇]", linha) and LINK.search(linha):
            resto = LINK.sub("", re.sub(r"^- \S+ \*\*[^*]*\*\*", "", linha))
            if len(re.findall(r"\w+", resto)) < 3:
                ruins.append(linha)
    return ruins


def com_propriedades(texto: str, lados: dict[str, list[str]]) -> str:
    m = FRONTMATTER.match(texto)
    if not m:
        raise ValueError("nota sem frontmatter")
    linhas = ""
    for campo in LADOS.values():
        alvos = lados.get(campo, [])
        if len(alvos) == 1:
            linhas += f'{campo}: "[[{alvos[0]}]]"\n'
        elif alvos:
            linhas += f"{campo}:\n" + "".join(f'  - "[[{a}]]"\n' for a in alvos)
    return f"---\n{PROPRIEDADES.sub('', m.group(1))}{linhas}---\n{texto[m.end():]}"


def rascunho(texto: str) -> bool:
    m = FRONTMATTER.match(texto)
    return bool(m and re.search(r"^draft:\s*['\"]?true", m.group(1), re.M))


def ler(p: Path) -> str:
    return p.read_bytes().decode("utf-8").replace("\r\n", "\n")


def indice(conteudo: Path) -> dict[str, list[Path]]:
    notas: dict[str, list[Path]] = {}
    for p in conteudo.rglob("*.md"):
        if not FORA & set(p.relative_to(conteudo).parts):
            notas.setdefault(p.stem.lower(), []).append(p)
    for p in (conteudo / RASCUNHOS).rglob("*.md"):  # notas do mesmo lote se citam antes de ir para o site
        notas.setdefault(p.stem.lower(), []).append(p)
    return notas


def conferir(nota: Path, notas: dict[str, list[Path]], gravar: bool) -> tuple[str, bool]:
    texto = ler(nota)
    lados = ligacoes(texto)
    if not lados:
        return "sem bússola", False
    problemas = [f"sem motivo: {linha}" for linha in sem_motivo(texto)]
    for alvo in (a for alvos in lados.values() for a in alvos):
        destinos = notas.get(nome(alvo), [])
        if not destinos:
            problemas.append(f"nota não encontrada: {alvo}")
        elif not rascunho(texto) and all(rascunho(ler(d)) for d in destinos):
            problemas.append(f"aponta para rascunho: {alvo}")
    if problemas:
        return "ERRO: " + "; ".join(problemas), True
    novo = com_propriedades(texto, lados)
    # A ordem das propriedades não importa: só o valor de cada uma.
    if sorted(novo.splitlines()) == sorted(texto.splitlines()):
        return "ok", False
    if gravar:
        crlf = b"\r\n" in nota.read_bytes()
        nota.write_bytes((novo.replace("\n", "\r\n") if crlf else novo).encode("utf-8"))
    return "propriedades atualizadas" if gravar else "propriedades diferentes do texto (use --gravar)", False


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("alvos", nargs="+", type=Path)
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--conteudo", type=Path, default=Path(__file__).resolve().parents[2] / "content")
    a = ap.parse_args(argv)
    notas = indice(a.conteudo)
    falhou = False
    for alvo in a.alvos:
        if not alvo.exists():
            print(f"ERRO: não existe: {alvo}")
            falhou = True
            continue
        for nota in sorted(alvo.rglob("*.md")) if alvo.is_dir() else [alvo]:
            situacao, erro = conferir(nota, notas, a.gravar)
            falhou |= erro
            print(f"{nota.name}: {situacao}")
    return int(falhou)


if __name__ == "__main__":
    sys.exit(main())
