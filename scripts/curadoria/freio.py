"""Freio dos curadores: diz em quantos dias, e com quantos itens, há relatórios esperando resposta.

Uso: python -X utf8 scripts/curadoria/freio.py --fila A/fila.json --fila B/fila.json
Saída: {"dias": [...], "lotes": [[grupo, lote], ...], "parar": true|false, "parar_teologia": true|false, "itens": {grupo: n}, "cheios": [grupo, ...]}
O grupo é a pasta da fila, menos nos itens de teologia, que são do Esdras e formam o grupo "teologia" (decisão do autor em 26/12/2026).
`dias` e `parar` valem para os dois curadores; `parar_teologia`, só para o Esdras; `cheios`, só para o dono daquele grupo.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LIMITE_DE_DIAS = 2
TEOLOGIA = "teologia"
LIMITE_DE_ITENS = 5  # por curador, e outros 5 para o Esdras: o limite de trabalho em andamento do Kanban


def eh_teologia(item: dict) -> bool:
    """Nota do site ou do vault antigo que é do Esdras, e não do curador-notas."""
    return item.get("origem", "").startswith(("teologia/", "22-Teologia/"))


def grupo(item: dict, fila: Path) -> str:
    return TEOLOGIA if eh_teologia(item) else fila.parent.name


def lotes_abertos(filas: list[Path]) -> list[tuple[str, str]]:
    """(grupo, lote) de cada lote com item aguardando o usuário, do mais antigo ao mais novo."""
    lotes = set()
    for fila in filas:
        if fila.exists():
            for item in json.loads(fila.read_text(encoding="utf-8"))["itens"]:
                if item["status"] == "aguardando-voce" and item.get("lote"):
                    lotes.add((grupo(item, fila), item["lote"]))
    return sorted(lotes, key=lambda lote: (lote[1], lote[0]))


def dias_abertos(filas: list[Path], teologia: bool = False) -> list[str]:
    """Datas em aberto dos curadores ou, com teologia=True, do Esdras. O lote dele é "AAAA-MM-DD-teologia"."""
    return sorted({lote[:10] for nome, lote in lotes_abertos(filas) if (nome == TEOLOGIA) == teologia})


def itens_abertos(filas: list[Path]) -> dict[str, int]:
    itens = {}
    for fila in filas:
        if fila.exists():
            itens.setdefault(fila.parent.name, 0)
            for item in json.loads(fila.read_text(encoding="utf-8"))["itens"]:
                if item["status"] == "aguardando-voce":
                    itens[grupo(item, fila)] = itens.get(grupo(item, fila), 0) + 1
    return itens


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fila", type=Path, action="append", required=True, help="fila.json de um curador; repetível")
    a = ap.parse_args(argv)
    dias = dias_abertos(a.fila)
    itens = itens_abertos(a.fila)
    print(json.dumps({"dias": dias, "lotes": lotes_abertos(a.fila), "parar": len(dias) >= LIMITE_DE_DIAS,
                      "parar_teologia": len(dias_abertos(a.fila, teologia=True)) >= LIMITE_DE_DIAS, "itens": itens,
                      "cheios": [pasta for pasta, n in itens.items() if n >= LIMITE_DE_ITENS]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
