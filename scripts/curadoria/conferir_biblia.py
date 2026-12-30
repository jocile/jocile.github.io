"""Confere as referências bíblicas de uma nota no texto da NAA.

Diz se o versículo existe e mostra o texto. Se ele sustenta a frase da nota, quem julga é quem lê: "Gênesis 18:4" existe,
mas fala de água para lavar os pés, e não da onipotência.

Uso:
  conferir_biblia.py NOTA.md [NOTA.md ...] [--so-problemas]    todas as referências das notas (sai com 1 se houver problema)
  conferir_biblia.py --ref "Nm 23:19; Gn 6"                    só o texto dessas passagens; sem versículo, o capítulo inteiro
  conferir_biblia.py --ref "Nm 23:19; Gn 6" --link             o link em Markdown de cada uma, para comparar traduções no bolls.life
A pasta da Bíblia vem da chave "biblioteca" de ~/.claude/curador.json (ou de --biblia). Só leitura.
Situações: ok | grafia (nome do livro escrito errado) | sem-numero ("Pedro 2:19": 1 ou 2?) | nao-existe (capítulo ou versículo) |
capitulo (sem versículo, o capítulo existe)
A numeração varia entre traduções: 2 Coríntios 13:14 de outras é 13:13 na NAA. Confira antes de chamar "nao-existe" de erro.
No fim de cada nota, avisa em que linhas há números de versículo que ele não soube ligar a um livro, ou livro sem capítulo ("Sal:27"): esses se conferem lendo.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

PASTA_NAA = "A Biblia Sagrada (NAA)"
# Pasta do livro na NAA: abreviações, sem acento e em minúsculas. O nome completo entra sozinho.
LIVROS = {
    "Gênesis": "gn gen", "Êxodo": "ex exo exod", "Levítico": "lv lev", "Números": "nm num", "Deuteronômio": "dt deut", "Josué": "js jos",
    "Juízes": "jz juiz", "Rute": "rt", "1 Samuel": "1sm 1sam", "2 Samuel": "2sm 2sam", "1 Reis": "1rs 1re", "2 Reis": "2rs 2re",
    "1 Crônicas": "1cr 1cro 1cron", "2 Crônicas": "2cr 2cro 2cron", "Esdras": "ed esd", "Neemias": "ne nee neem", "Ester": "et est",
    "Jó": "", "Salmos": "sl sal salmo", "Provérbios": "pv prov proverbio", "Eclesiastes": "ec ecl ecles",
    "Cântico dos Cânticos": "ct cant cantares canticos cantico", "Isaías": "is isa", "Jeremias": "jr jer", "Lamentações": "lm lam",
    "Ezequiel": "ez ezeq", "Daniel": "dn dan", "Oseias": "os ose", "Joel": "jl", "Amós": "am", "Obadias": "ob obad abdias", "Jonas": "jn jon",
    "Miqueias": "mq miq", "Naum": "na", "Habacuque": "hc hab", "Sofonias": "sf sof", "Ageu": "ag", "Zacarias": "zc zac", "Malaquias": "ml mal",
    "Mateus": "mt mat", "Marcos": "mc mar marc", "Lucas": "lc luc", "João": "jo joa", "Atos": "at ats", "Romanos": "rm rom", "1 Coríntios": "1co 1cor",
    "2 Coríntios": "2co 2cor", "Gálatas": "gl gal", "Efésios": "ef efe efes efs", "Filipenses": "fp fl fil filip", "Colossenses": "cl col",
    "1 Tessalonicenses": "1ts 1tess", "2 Tessalonicenses": "2ts 2tess", "1 Timóteo": "1tm 1tim", "2 Timóteo": "2tm 2tim", "Tito": "tt tit",
    "Filemon": "fm filem", "Hebreus": "hb heb hebr", "Tiago": "tg tia", "1 Pedro": "1pe 1pd 1ped", "2 Pedro": "2pe 2pd 2ped", "1 João": "1jo",
    "2 João": "2jo", "3 João": "3jo", "Judas": "jd jud", "Apocalipse": "ap apo apoc",
}
DE_UM_CAPITULO = {"Obadias", "Filemon", "2 João", "3 João", "Judas"}
SO_COM_DOIS_PONTOS = {"os", "na"}  # "Os 144.000" e "na 1.2" são texto comum
PEDEM_NUMERO = {"samuel", "reis", "cronicas", "corintios", "tessalonicenses", "timoteo", "pedro"}
MAX_VERSOS = 12

NUMERO = r"(?:(?:[1-3]|I{1,3})\s?[ªºa]?\s?)?"
VERSO = r"\d{1,3}(?!\d)(?:\s?[-–—]\s?\d{1,3}(?:[:.]\d{1,3})?)?[a-c]?(?![\wÀ-ú])"
LISTA = rf"{VERSO}(?:\s?,\s?{VERSO}(?!\s?[ªº]?\s?[A-ZÀ-Ú]|\s?[:.]\d))*"
CITACAO = re.compile(rf"(?<![\wÀ-ú])(?P<livro>{NUMERO}[A-ZÀ-Ú][a-zà-ú]+(?:\sdos\sC[âa]nticos)?)\.?\s?"
                     rf"(?P<resto>\d{{1,3}}\s?[:.]\s?{LISTA}(?:\s?;\s?\d{{1,3}}[:.]{LISTA})*|\d{{1,3}}(?![\d:.,]*\d)(?!\s?[ªºa]?\s(?:Sam|Reis|Cr[ôo]|Cor[íi]|Tess|Tim|Ped|João)))")
SEM_LIVRO = re.compile(r"(?<![\d:.])\d{1,3}:\d{1,3}(?!\d)|(?<=\()\d{1,3}\.\d{1,3}(?!\d)")
SEM_CAPITULO = re.compile(rf"(?<![\wÀ-ú])({NUMERO}[A-ZÀ-Ú][a-zà-ú]+)\.?:\d")  # "Sal:27": o capítulo se perdeu
PARTE = re.compile(rf"(\d{{1,3}})\s?[:.]\s?({LISTA})")


def sem_acento(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn").lower()


def chave(livro: str) -> str:
    m = re.match(r"\s*([1-3]|I{1,3})\s?[ªºa]?\s?(?=[A-ZÀ-Ú])", livro)
    numero, nome = ("", livro.strip()) if not m else (str(len(m[1]) if m[1].startswith("I") else m[1]), livro[m.end():])
    return numero + re.sub(r"\s+", "", sem_acento(nome))


NOMES = {chave(nome): nome for nome in LIVROS if nome != "Jó"}
ABREVIADOS = NOMES | {abrev: nome for nome, lista in LIVROS.items() for abrev in lista.split()}


def achar_livro(texto: str) -> tuple[str | None, bool]:
    """(pasta do livro, a grafia está certa?)"""
    if unicodedata.normalize("NFC", texto.strip()).lower() == "jó":
        return "Jó", True
    k = chave(texto)
    if k in ABREVIADOS:
        return ABREVIADOS[k], True
    if k not in PEDEM_NUMERO and len(k) >= 5 and (perto := difflib.get_close_matches(k, NOMES, n=1, cutoff=0.85)):
        return NOMES[perto[0]], False
    return None, False


@lru_cache(maxsize=None)
def capitulo(biblia: Path, livro: str, numero: int) -> dict[int, str]:
    """{versículo: texto}; vazio se o capítulo não existe."""
    arq = next((p for p in (biblia / livro).glob("*.md") if re.search(rf"\s{numero}$", p.stem)), None)
    if not arq:
        return {}
    partes = re.split(r"^#{6}\s+(\d+)\s*$", arq.read_text(encoding="utf-8"), flags=re.M)
    return {int(partes[i]): " ".join(partes[i + 1].split("\n***")[0].split()) for i in range(1, len(partes) - 1, 2)}


def passagem(biblia: Path, livro: str, cap: int, versos: str | None) -> tuple[bool, str]:
    """(existe?, texto ou motivo)"""
    texto = capitulo(biblia, livro, cap)
    if not texto:
        return False, f"{livro} não tem capítulo {cap}"
    if versos is None:
        return True, f"{len(texto)} versículos"
    pedidos: list[int] = []
    for trecho in versos.split(","):
        m = re.match(r"\s*(\d+)(?:\s?[-–—]\s?(\d+)(?:[:.](\d+))?)?", trecho)
        inicio, fim = int(m[1]), int(m[2] or m[1])
        if m[3]:  # passa para outro capítulo: 1:1-2:3
            if int(m[3]) not in capitulo(biblia, livro, fim):
                return False, f"{livro} {fim}:{m[3]} não existe"
            fim = max(texto)
        if fim < inicio:
            return False, f"intervalo invertido: {trecho.strip()}"
        pedidos += range(inicio, fim + 1)
    if faltam := [v for v in pedidos if v not in texto]:
        return False, f"{livro} {cap} vai até o versículo {max(texto)}; não há {faltam[0]}"
    corte = " […]" if len(pedidos) > MAX_VERSOS else ""
    return True, " ".join(f"({v}) {texto[v]}" for v in pedidos[:MAX_VERSOS]) + corte


def endereco(ref: str) -> str:
    """Página do bolls.life, onde se troca e compara a tradução. Lá os livros são numerados na ordem de LIVROS."""
    livro, resto = ref.rsplit(" ", 1) if ":" not in ref else re.match(r"(.+?) (\d+:.+)", ref).groups()
    cap, _, versos = resto.partition(":")
    verso = re.match(r"\s*(\d*)", versos)[1]
    return f"https://bolls.life/NAA/{list(LIVROS).index(livro) + 1}/{cap}/" + (f"{verso}/" if verso else "")


def limpar(linha: str) -> str:
    """Tira endereços e nomes de arquivo, que trazem números que não são referência."""
    linha = re.sub(r"https?://[^\s)>\]]+|\]\([^)]*\)|!\[\[[^\]]*\]\]", " ", linha)
    return re.sub(r"[*_`]", "", linha)


def linhas(texto: str):
    """(número, linha limpa), sem os blocos de código; diagrama Mermaid entra, porque também cita."""
    codigo = False
    for n, linha in enumerate(texto.splitlines(), 1):
        if re.match(r"\s*(?:>\s*)*```", linha):
            codigo = not codigo and bool(re.search(r"```\s*\w", linha)) and "mermaid" not in linha
        elif not codigo:
            yield n, limpar(linha)


def nao_lidas(texto: str) -> list[int]:
    """Linhas com número de versículo sem um livro reconhecido ao lado."""
    def tirar(m: re.Match) -> str:
        return " " if achar_livro(m["livro"])[0] or chave(m["livro"]) in PEDEM_NUMERO else m[0]

    return [n for n, linha in linhas(texto)
            if SEM_LIVRO.search(CITACAO.sub(tirar, linha)) or any(achar_livro(m[1])[0] for m in SEM_CAPITULO.finditer(linha))]


def citacoes(texto: str, biblia: Path) -> list[dict]:
    saida = []
    for n, linha in linhas(texto):
        for m in CITACAO.finditer(linha):
            if chave(m["livro"]) in PEDEM_NUMERO and re.search(r"[:.]", m["resto"]):
                saida.append({"linha": n, "escrito": m["livro"].strip(), "ref": f"? {m['livro'].strip()} {m['resto']}", "situacao": "sem-numero",
                              "texto": "falta dizer qual dos livros"})
                continue
            livro, certa = achar_livro(m["livro"])
            tem_verso = re.search(r"[:.]", m["resto"])
            if not livro or (chave(m["livro"]) in SO_COM_DOIS_PONTOS and ":" not in m["resto"]) or (not tem_verso and not certa):
                continue
            partes = PARTE.findall(m["resto"]) if tem_verso else [(m["resto"], None)]
            if not tem_verso and livro in DE_UM_CAPITULO:
                partes = [("1", m["resto"])]
            for cap, versos in partes:
                existe, detalhe = passagem(biblia, livro, int(cap), versos)
                situacao = "nao-existe" if not existe else "grafia" if not certa else "ok" if versos else "capitulo"
                saida.append({"linha": n, "escrito": m["livro"].strip(), "ref": f"{livro} {cap}" + (f":{versos.strip()}" if versos else ""),
                              "situacao": situacao, "texto": detalhe})
    return saida


def pasta_da_biblia() -> Path | None:
    arq = Path.home() / ".claude" / "curador.json"
    base = json.loads(arq.read_text(encoding="utf-8")).get("biblioteca") if arq.exists() else None
    return Path(base) / PASTA_NAA if base else None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notas", type=Path, nargs="*")
    ap.add_argument("--ref", help="passagens para ler, separadas por ;")
    ap.add_argument("--link", action="store_true", help="com --ref: só os links para comparar traduções")
    ap.add_argument("--biblia", type=Path)
    ap.add_argument("--so-problemas", action="store_true")
    a = ap.parse_args(argv)
    biblia = a.biblia or pasta_da_biblia()
    if not biblia or not biblia.is_dir():
        print(f"Bíblia não encontrada ({biblia}). Não cite de memória: pare e avise.", file=sys.stderr)
        return 2
    if not a.notas and not a.ref:
        ap.error("diga uma nota ou --ref")

    if a.ref:
        achadas = citacoes(a.ref, biblia)
        for c in achadas:
            if a.link and c["situacao"] in ("ok", "grafia", "capitulo"):
                print(f"[{c['ref']}]({endereco(c['ref'])})")
                continue
            if c["situacao"] == "capitulo":
                livro, cap = c["ref"].rsplit(" ", 1)
                c["texto"] = " ".join(f"({v}) {t}" for v, t in capitulo(biblia, livro, int(cap)).items())
            print(f"{c['ref']} [{c['situacao']}] {c['texto']}\n")
        if not achadas:
            print("Nenhuma referência reconhecida.")
        return int(not achadas or any(c["situacao"] == "nao-existe" for c in achadas))

    problemas = 0
    for nota in a.notas:
        texto = nota.read_text(encoding="utf-8", errors="replace")
        achadas = citacoes(texto, biblia)
        ruins = [c for c in achadas if c["situacao"] not in ("ok", "capitulo")]
        problemas += len(ruins)
        print(f"## {nota.stem}: {len(achadas)} referências, {len(ruins)} com problema")
        for c in ruins if a.so_problemas else ruins + [c for c in achadas if c not in ruins]:
            escrito = "" if c["situacao"] in ("ok", "capitulo") else f' (escrito "{c["escrito"]}")'
            print(f"- linha {c['linha']} [{c['situacao']}] {c['ref']}{escrito}: {c['texto']}")
        if resto := nao_lidas(texto):
            print(f"- não lidas, conferir na nota: linhas {', '.join(map(str, resto))}")
    return int(bool(problemas))


if __name__ == "__main__":
    sys.exit(main())
