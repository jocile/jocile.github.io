"""Triagem de origem das notas, uma pasta por vez.

Para pastas em que a maioria é cópia de textos que o autor estava lendo: a pasta inteira é tratada como cópia, e ele marca só o que é dele.
Em teologia/, desde 26/12/2026, nem isso: tudo é cópia (assumir-copias). As outras pastas, só com --pasta, porque nelas a maioria é do autor (medição de 24/12/2026).
Os sinais (ortografia anterior a 2009, parágrafos muito longos, restos de IA) só ordenam a lista.

Uso, sempre com --fila content/private/claude/curadoria/fila.json --novo content:
  triagem_origem.py aplicar --diario content/private/claude/curadoria/diario    lê a pasta conferida no relatório e grava a resposta na fila
  triagem_origem.py proximas                                            as cópias da pasta em andamento, para reescrever (sai com 1 se não houver)
  triagem_origem.py perguntar [--pasta "notas/X"] [--dry-run]            imprime a seção do relatório com a próxima pasta
  triagem_origem.py assumir-copias --pasta "Doutrina de Deus" --dia DIA   só teologia/: a pasta toda é cópia, sem perguntar (decisão de 26/12/2026)
  triagem_origem.py sinais NOTA.md                                      os sinais de uma nota só, antes de revisá-la
  triagem_origem.py comparar ANTIGA.md NOVA.md                          trechos de 6 palavras ou mais iguais nas duas (sai com 1 se houver)

Com --area teologia (o Esdras) ou --area notas (o curador-notas), perguntar, aplicar e proximas só veem as pastas daquele agente.
O relatório do Esdras é AAAA-MM-DD-teologia.md; por isso, ele usa perguntar --dia AAAA-MM-DD-teologia.

Campos gravados no item da fila (o status não muda, então a triagem não aciona o freio):
  origem_perguntada: data do relatório · origem_texto: copia ou minha · fonte_informada
Nenhum comando altera as notas do site.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

from freio import eh_teologia
from montar_fila import FRONTMATTER, frontmatter, ler

PASTA_DE_COPIAS = "teologia/"
SECAO = "## Triagem de origem"
CONFERIDO = "pasta conferida"
FALTA_POUCO = 4  # cópias por reescrever; com mais do que isso, a próxima pasta espera

# Só palavras que mudaram no Acordo Ortográfico de 2009; "ideia" e "Judeia" de hoje não contam.
ANTIGA = re.compile(r"\b(?:\w*[qg]ü[eiéê]\w*|idéia\w*|platéia\w*|judéia|galiléia|assembléia\w*|européi\w*|hebréi\w*|heróic\w*|"
                    r"apóia\w*|vôos?|enjôos?|crêem|lêem|dêem|vêem|perdôo|abençôo)\b", re.I)
IA = re.compile(r"fontes? fornecid\w+|as fontes (?:indicam|argumentam|enfatizam|descrevem|apresentam)|ok, eu preciso|vou me certificar|"
                r"é importante (?:destacar|ressaltar|notar)|desempenha\w* um papel (?:crucial|fundamental)|"
                r"\(\d{1,2}:\d{2}(?:-\d{1,2}:\d{2})?\)", re.I)
FONTE = re.compile(r"^#+\s*\**\s*(?:refer[êe]ncias?|fontes?|bibliografia)|https?://|\bISBN\b|\bEditora\b", re.I | re.M)
MIN_ANTIGAS, PARAGRAFO_LONGO, PARTE_LONGA, MIN_IA = 3, 60, 0.45, 2
MARCADOR = r"[ \t]*(?:[-*+]|\d+[.)])[ \t]+"


def sinais(texto: str) -> dict:
    corpo = FRONTMATTER.sub("", texto, count=1).replace("\r\n", "\n")
    prosa = re.sub(r"^```.*?^```[^\n]*$|<!--.*?-->", "", corpo, flags=re.S | re.M)
    prosa = re.sub(rf"^(?={MARCADOR})", "\n", prosa, flags=re.M)  # cada item de lista é um bloco, não um parágrafo gigante
    paragrafos = [p.strip() for p in re.split(r"\n\s*\n", prosa) if p.strip() and not re.match(r"\s*(?:\||#|>? ?\[!)", p)]
    palavras = len(re.findall(r"\w+", corpo))
    longas = sum(n for p in paragrafos if (n := len(p.split())) >= PARAGRAFO_LONGO)
    antigas = ANTIGA.findall(prosa)
    parte_longa = longas / palavras if palavras else 0.0
    return {
        "palavras": palavras,
        "parte_longa": round(parte_longa, 2),
        "antigas": sorted({a.lower() for a in antigas}),
        "ia": IA.findall(prosa),
        "fonte": bool(FONTE.search(corpo)),
        "suspeita": len(antigas) >= MIN_ANTIGAS or parte_longa >= PARTE_LONGA,
    }


def trechos_iguais(antigo: str, novo: str, n: int = 6) -> list[str]:
    """Sequências de n palavras ou mais do texto novo que já estavam no antigo, sem ligar para pontuação e maiúsculas."""
    def palavras(texto: str) -> list[str]:
        return re.findall(r"\w+", FRONTMATTER.sub("", texto, count=1))

    minusculas = [p.lower() for p in palavras(antigo)]
    conhecidas = {tuple(minusculas[i:i + n]) for i in range(len(minusculas) - n + 1)}
    lista, achados, i = palavras(novo), [], 0
    while i <= len(lista) - n:
        fim = i
        while fim <= len(lista) - n and tuple(p.lower() for p in lista[fim:fim + n]) in conhecidas:
            fim += 1
        if fim > i:
            achados.append(" ".join(lista[i:fim + n - 1]))
        i = max(fim, i + 1)
    return achados


def oculta(texto: str) -> bool:
    return bool(re.search(r"^draft:\s*['\"]?true", frontmatter(texto), re.M))


def titulo(texto: str, caminho: Path) -> str:
    m = re.search(r"^title:\s*['\"]?(.+?)['\"]?\s*$", frontmatter(texto), re.M)
    return re.sub(r"[|\[\]]", " ", m.group(1) if m else caminho.stem).strip()


def pendentes(itens: list[dict], novo: Path) -> list[dict]:
    return [i for i in itens if i["fase"] == "revisar-existente" and i["status"] == "pendente"
            and (novo / i["origem"]).exists()]


def em_aberto(itens: list[dict], novo: Path) -> list[dict]:
    return [i for i in pendentes(itens, novo) if i.get("origem_perguntada") and not i.get("origem_texto")]


def pasta(item: dict) -> str:
    """A pasta onde a nota está; subpasta ("Escatologia/7 igrejas") é outro lote."""
    return item["origem"].rpartition("/")[0]


def linha_da_nota(item: dict, texto: str, s: dict) -> str:
    partes = [f"- [ ] **[[{item['origem'].removesuffix('.md')}|{titulo(texto, Path(item['origem']))}]]**",
              f"{s['palavras']:,} palavras".replace(",", "."), "cita fonte" if s["fonte"] else "sem fonte"]
    if s["suspeita"]:
        partes.append("sinal de cópia")
    if len(s["ia"]) >= MIN_IA:
        partes.append("restos de IA")
    if oculta(texto):
        partes.append("oculta no site, aberta no GitHub")
    return " · ".join(partes)


def perguntar(itens: list[dict], novo: Path, dia: str, escolhida: str | None = None) -> str:
    """Texto da seção do relatório; grava a data nas notas da pasta perguntada."""
    if abertas := em_aberto(itens, novo):
        dias = ", ".join(sorted({f"[[curadoria/diario/{i['origem_perguntada']}|{i['origem_perguntada']}]]" for i in abertas}))
        return f"{SECAO}: {pasta(abertas[0])}\n\nFalta você conferir esta pasta no relatório de {dias}. A próxima só sai depois dela.\n"
    if len(faltam := copias(itens, novo)) > FALTA_POUCO:
        return f"Ainda há {len(faltam)} cópias por reescrever em {pasta(faltam[0])}. A próxima pasta espera.\n"
    pedida = (escolhida or "").strip("/").lower()
    pastas: dict[str, list] = {}
    for item in pendentes(itens, novo):
        quer = pasta(item).lower() in (pedida, PASTA_DE_COPIAS + pedida) if pedida else item["origem"].startswith(PASTA_DE_COPIAS)
        if quer and not item.get("origem_texto"):
            texto = ler(novo / item["origem"])
            pastas.setdefault(pasta(item), []).append((item, texto, sinais(texto)))
    if not pastas:
        return "Nenhuma nota esperando a triagem de origem" + (f" em {escolhida}.\n" if escolhida else ".\n")
    # Primeiro a pasta com mais texto suspeito no ar.
    nome = min(pastas, key=lambda p: (-sum(s["palavras"] for _, texto, s in pastas[p] if s["suspeita"] and not oculta(texto)), p))
    notas = sorted(pastas[nome], key=lambda n: (0 if n[2]["suspeita"] else 1 if len(n[2]["ia"]) >= MIN_IA else 2, oculta(n[1]), n[2]["fonte"],
                                                -n[2]["palavras"], n[0]["origem"]))
    for item, _, _ in notas:
        item["origem_perguntada"] = dia
    return "\n".join([f"{SECAO}: {nome}", "",
                      f"Vou tratar as {len(notas)} notas desta pasta como **cópia** e reescrevê-las em resumo próprio. Marque só as que são **suas**. "
                      "Se lembrar do livro, escreva `fonte: nome` no fim da linha.", "",
                      *(linha_da_nota(*n) for n in notas), "",
                      f"- [ ] {CONFERIDO}: o que ficou sem marca é cópia", ""])


def respostas(relatorio: str) -> dict[str, tuple[bool, str]] | None:
    """{caminho da nota: (é do autor?, fonte escrita por ele)}, só da seção da triagem; None se a pasta não foi conferida."""
    if SECAO not in relatorio:
        return None
    secao = re.split(r"^## ", relatorio.split(SECAO, 1)[1], maxsplit=1, flags=re.M)[0]
    if not re.search(rf"^- \[[xX]\] {CONFERIDO}", secao, re.M):
        return None
    saida = {}
    for m in re.finditer(rf"^- \[([ xX])\] .*?\[\[([^|\]\n]+)\|[^\n]*?(?:\bfonte:[ \t]*(\S[^\n]*))?$", secao, re.M | re.I):
        saida[f"{m.group(2)}.md"] = (m.group(1) != " ", (m.group(3) or "").strip())
    return saida


def aplicar(itens: list[dict], novo: Path, diario: Path) -> dict[str, list[str]]:
    resultado: dict[str, list[str]] = {"copias": [], "minhas": [], "abertas": []}
    lidos: dict[str, dict | None] = {}
    for item in em_aberto(itens, novo):
        data, origem = item["origem_perguntada"], item["origem"]
        if data not in lidos:
            arq = diario / f"{data}.md"
            lidos[data] = respostas(ler(arq)) if arq.exists() else None
        if (resposta := lidos[data]) is None:
            resultado["abertas"].append(origem)
        elif origem not in resposta:  # o autor apagou a linha: pergunta de novo em outro dia
            del item["origem_perguntada"]
        else:
            minha, fonte = resposta[origem]
            item["origem_texto"] = "minha" if minha else "copia"
            if fonte:
                item["fonte_informada"] = fonte
            resultado["minhas" if minha else "copias"].append(origem)
    for lista in resultado.values():
        lista.sort(key=lambda origem: (not sinais(ler(novo / origem))["suspeita"], sinais(ler(novo / origem))["fonte"], origem))
    return resultado


def copias(itens: list[dict], novo: Path) -> list[dict]:
    """Cópias por reescrever, a pasta conferida há mais tempo primeiro."""
    return sorted((i for i in pendentes(itens, novo) if i.get("origem_texto") == "copia"), key=lambda i: (i.get("origem_perguntada", ""), pasta(i)))


def assumir_copias(itens: list[dict], novo: Path, dia: str, escolhida: str) -> list[str]:
    """Marca como cópia toda a pasta de teologia; o que o autor já marcou não muda."""
    pedida = escolhida.strip("/").lower()
    notas = [i for i in pendentes(itens, novo) if eh_teologia(i) and not i.get("origem_texto")
             and pasta(i).lower() in (pedida, PASTA_DE_COPIAS + pedida)]
    for item in notas:
        item.setdefault("origem_perguntada", dia)
        item["origem_texto"] = "copia"
    return [i["origem"] for i in notas]


def proximas(itens: list[dict], novo: Path) -> dict | None:
    if not (faltam := copias(itens, novo)):
        return None
    nome = pasta(faltam[0])
    notas = [{"origem": i["origem"], "palavras": sinais(ler(novo / i["origem"]))["palavras"], "fonte_informada": i.get("fonte_informada")}
             for i in faltam if pasta(i) == nome]
    return {"pasta": nome, "notas": sorted(notas, key=lambda n: (-n["palavras"], n["origem"]))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="comando", required=True)
    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument("--fila", type=Path, required=True)
    comum.add_argument("--novo", type=Path, required=True, help="pasta content/ do site")
    comum.add_argument("--area", choices=("teologia", "notas"), help="só as pastas desse agente")
    p = sub.add_parser("perguntar", parents=[comum])
    p.add_argument("--pasta", help='ex.: "Escatologia/7 igrejas" (dentro de teologia/) ou "notas/Python"; a subpasta não vai junto')
    p.add_argument("--dia", default=date.today().isoformat())
    p.add_argument("--dry-run", action="store_true", help="não grava nada")
    p = sub.add_parser("aplicar", parents=[comum])
    p.add_argument("--diario", type=Path, required=True)
    sub.add_parser("proximas", parents=[comum])
    p = sub.add_parser("assumir-copias", parents=[comum])
    p.add_argument("--pasta", required=True)
    p.add_argument("--dia", default=date.today().isoformat())
    p = sub.add_parser("sinais")
    p.add_argument("nota", type=Path)
    p = sub.add_parser("comparar")
    p.add_argument("antiga", type=Path)
    p.add_argument("nova", type=Path)
    a = ap.parse_args(argv)

    if a.comando == "sinais":
        print(json.dumps(sinais(ler(a.nota)), ensure_ascii=False))
        return 0
    if a.comando == "comparar":
        iguais = trechos_iguais(ler(a.antiga), ler(a.nova))
        print("\n".join(iguais) or "Nenhum trecho de 6 palavras ou mais em comum.")
        return int(bool(iguais))

    fila = json.loads(ler(a.fila))
    itens = [i for i in fila["itens"] if not a.area or eh_teologia(i) == (a.area == "teologia")]  # os mesmos dicionários da fila
    if a.comando == "proximas":
        lote = proximas(itens, a.novo)
        print(json.dumps(lote, ensure_ascii=False, indent=1))
        return 0 if lote else 1
    codigo = 0
    if a.comando == "assumir-copias":
        notas = assumir_copias(itens, a.novo, a.dia, a.pasta)
        print(json.dumps({"copias": len(notas), "notas": notas}, ensure_ascii=False, indent=1))
        codigo = int(not notas)
    elif a.comando == "perguntar":
        print(perguntar(itens, a.novo, a.dia, a.pasta))
    else:
        print(json.dumps(aplicar(itens, a.novo, a.diario), ensure_ascii=False, indent=1))
    if a.comando != "perguntar" or not a.dry_run:
        with a.fila.open("w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(fila, ensure_ascii=False, indent=1))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
