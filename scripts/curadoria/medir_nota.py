"""Mede se uma nota está cansativa: palavras visíveis, palavras recolhidas e recursos visuais.

Uso: python -X utf8 scripts/curadoria/medir_nota.py nota.md [outra.md ...] [--limite 700]
Não contam como visíveis: frontmatter, código, comentários e o conteúdo de callout recolhido (`> [!tipo]-`).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def medir(texto: str) -> dict[str, int]:
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto.replace("\r\n", "\n"), flags=re.S)
    visuais = len(re.findall(r"!\[|^(?:> ?)*```mermaid|<progress\b|^(?:> ?)*\|(?: ?:?-+:? ?\|)+ *$", texto, flags=re.M))
    texto = re.sub(r"^(?:> ?)*```.*?^(?:> ?)*```[^\n]*$|<!--.*?-->|%%.*?%%", "", texto, flags=re.S | re.M)
    texto = re.sub(r"!\[\[[^\]]*\]\]|!\[[^\]]*\]\([^)]*\)|<[^>\n]+>", " ", texto)
    texto = re.sub(r"\[\[(?:[^\]|]*\\?\|)?([^\]]*)\]\]", r"\1", texto)
    texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texto)

    visiveis = recolhidas = 0
    recolhido = False
    for linha in texto.split("\n"):
        if m := re.match(r"> ?\[!\w+\]([-+]?)", linha):
            recolhido = m[1] == "-"
            visiveis += len(re.findall(r"\w[\w'’-]*", linha[m.end():]))
            continue
        recolhido = recolhido and linha.startswith(">")
        palavras = len(re.findall(r"\w[\w'’-]*", re.sub(r"\[!\w+\][-+]?", "", linha)))
        if recolhido:
            recolhidas += palavras
        else:
            visiveis += palavras
    return {"visiveis": visiveis, "recolhidas": recolhidas, "visuais": visuais}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notas", type=Path, nargs="+")
    ap.add_argument("--limite", type=int, default=700, help="300 para cursos, serviços e páginas de entrada; 700 para o resto")
    a = ap.parse_args(argv)
    acima = False
    for nota in a.notas:
        m = medir(nota.read_text(encoding="utf-8"))
        passou = m["visiveis"] > a.limite
        acima |= passou
        print(f"{'ACIMA' if passou else 'ok':5} {m['visiveis']:5} visíveis {m['recolhidas']:5} recolhidas {m['visuais']:3} visuais  {nota}")
    return int(acima)


if __name__ == "__main__":
    sys.exit(main())
