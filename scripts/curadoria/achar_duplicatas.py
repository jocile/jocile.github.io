"""Procura notas repetidas, comparando o texto e não o nome do arquivo.

Uso (a partir da raiz do site):
  python -X utf8 scripts/curadoria/achar_duplicatas.py --novo content \
      --antigo <vault> --fila content/private/claude/curadoria/fila.json

Mostra (1) itens pendentes do vault cujo texto já está em uma nota do site e
(2) pares de notas do site muito parecidos. Só lê: nunca altera nem apaga nada.
A porcentagem é a parte das sequências de 3 palavras da nota que existe na outra.
"""
import argparse
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

IGNORAR = {"private", "gemini-scribe", "assets", ".obsidian", ".trash"}
MINIMO = 40  # trigramas; notas menores que isso dão falso positivo


def trigramas(texto: str) -> set[tuple[str, ...]]:
    texto = re.sub(r"\A---\r?\n.*?\n---\r?\n", "", texto, flags=re.S)
    texto = re.sub(r"```(?:compressed-)?json.*?```|https?://\S+", " ", texto, flags=re.S)
    limpo = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()
    palavras = re.findall(r"\w+", limpo)
    return set(zip(palavras, palavras[1:], palavras[2:]))


def ler(p: Path) -> set[tuple[str, ...]]:
    return trigramas(p.read_text(encoding="utf-8", errors="replace"))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--novo", type=Path, required=True)
    ap.add_argument("--antigo", type=Path)
    ap.add_argument("--fila", type=Path)
    ap.add_argument("--limite", type=float, default=0.6, help="parte mínima em comum (padrão: 0.6)")
    a = ap.parse_args()

    site = {}
    for p in sorted(a.novo.rglob("*.md")):
        rel = p.relative_to(a.novo)
        if IGNORAR.isdisjoint(rel.parts) and len(t := ler(p)) >= MINIMO:
            site[rel.as_posix()] = t
    indice = defaultdict(list)
    for nome, t in site.items():
        for g in t:
            indice[g].append(nome)

    def parecidas(t, exceto=None):
        comuns = Counter(n for g in t for n in indice.get(g, ()) if n != exceto)
        return [(c / len(t), n) for n, c in comuns.most_common(3) if c / len(t) >= a.limite]

    if a.antigo and a.fila:
        print("## Pendentes do vault que já estão no site")
        achados = []
        for i in json.loads(a.fila.read_text(encoding="utf-8"))["itens"]:
            p = a.antigo / i["origem"]
            if i["id"].startswith("antigo:") and i["status"] in ("pendente", "em-triagem") and p.is_file():
                t = ler(p)
                if len(t) >= MINIMO and (r := parecidas(t)):
                    achados.append((*r[0], i["origem"]))
        for parte, nome, origem in sorted(achados, reverse=True):
            print(f"- {parte:.0%} `{origem}` → `{nome}`")

    print("\n## Notas do site parecidas entre si")
    pares = {}
    for nome, t in site.items():
        for parte, outra in parecidas(t, nome):
            par = tuple(sorted((nome, outra)))
            pares[par] = max(parte, pares.get(par, 0))
    for (x, y), parte in sorted(pares.items(), key=lambda k: -k[1]):
        print(f"- {parte:.0%} `{x}` ↔ `{y}`")


if __name__ == "__main__":
    main()
