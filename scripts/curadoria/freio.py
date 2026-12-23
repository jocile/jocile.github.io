"""Freio dos curadores: diz em quantos dias, e com quantos itens, há relatórios esperando resposta.

Uso: python -X utf8 scripts/curadoria/freio.py --fila A/fila.json --fila B/fila.json
Saída: {"dias": [...], "lotes": [[pasta, data], ...], "parar": true|false, "itens": {pasta: n}, "cheios": [pasta, ...]}
`parar` vale para os dois curadores; `cheios`, só para o dono daquela fila.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LIMITE_DE_DIAS = 2
LIMITE_DE_ITENS = 5  # por curador: o limite de trabalho em andamento do Kanban


def lotes_abertos(filas: list[Path]) -> list[tuple[str, str]]:
    """(pasta da fila, data) de cada lote com item aguardando o usuário, do mais antigo ao mais novo."""
    lotes = set()
    for fila in filas:
        if fila.exists():
            for item in json.loads(fila.read_text(encoding="utf-8"))["itens"]:
                if item["status"] == "aguardando-voce" and item.get("lote"):
                    lotes.add((fila.parent.name, item["lote"]))
    return sorted(lotes, key=lambda lote: (lote[1], lote[0]))


def dias_abertos(filas: list[Path]) -> list[str]:
    return sorted({dia for _, dia in lotes_abertos(filas)})


def itens_abertos(filas: list[Path]) -> dict[str, int]:
    return {fila.parent.name: sum(i["status"] == "aguardando-voce" for i in json.loads(fila.read_text(encoding="utf-8"))["itens"])
            for fila in filas if fila.exists()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fila", type=Path, action="append", required=True, help="fila.json de um curador; repetível")
    a = ap.parse_args(argv)
    dias = dias_abertos(a.fila)
    itens = itens_abertos(a.fila)
    print(json.dumps({"dias": dias, "lotes": lotes_abertos(a.fila), "parar": len(dias) >= LIMITE_DE_DIAS, "itens": itens,
                      "cheios": [pasta for pasta, n in itens.items() if n >= LIMITE_DE_ITENS]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
