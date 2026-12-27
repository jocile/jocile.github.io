"""Procura um assunto nos livros em PDF da biblioteca particular do autor e mostra a página e o trecho.

Uso:
  buscar_biblioteca.py --livros "Trindade|Deus é"                      só lista os livros cujo caminho casa com a expressão
  buscar_biblioteca.py --livros "Berkhof|Chafer" --termo "imut[áa]v|imutabil" --perto "arrepend"
  buscar_biblioteca.py --livros "Louis Berkhof" --pagina 51-52         o texto das páginas, para ler o contexto antes de citar
--perto exige as duas expressões na mesma página. As páginas são as do PDF, que costumam diferir das do livro impresso.
A biblioteca vem da chave "biblioteca" de ~/.claude/curador.json. Só leitura: PDF que não abre ou sem texto é avisado, e nenhum .exe é tocado.
Resultado vazio não prova que o livro não trata do assunto: a digitalização pode ter erros.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

LIMITE_DE_SEGUNDOS, LIMITE_DE_ACERTOS, CONTEXTO = 50, 4, 220


def paginas(pdf: Path):
    """(número, texto) de cada página."""
    import pymupdf  # aqui dentro para os testes e a ajuda não dependerem dele

    pymupdf.TOOLS.mupdf_display_errors(False)
    with pymupdf.open(pdf) as doc:
        for n, pagina in enumerate(doc, 1):
            yield n, re.sub(r"\s+", " ", pagina.get_text()).strip()


def procurar(textos, termo: str, perto: str | None = None) -> tuple[list[tuple[int, str]], int]:
    """([(página, trecho)], total de caracteres lidos)"""
    achados, lidos = [], 0
    for n, texto in textos:
        lidos += len(texto)
        if not re.search(termo, texto, re.I) or (perto and not re.search(perto, texto, re.I)):
            continue
        m = re.search(perto or termo, texto, re.I)
        achados.append((n, texto[max(0, m.start() - CONTEXTO):m.end() + CONTEXTO]))
    return achados, lidos


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--livros", required=True, help="expressão regular sobre o caminho do PDF")
    ap.add_argument("--termo")
    ap.add_argument("--perto")
    ap.add_argument("--pagina", help="51 ou 51-52")
    ap.add_argument("--biblioteca", type=Path)
    a = ap.parse_args(argv)
    config = Path.home() / ".claude" / "curador.json"
    base = a.biblioteca or Path(json.loads(config.read_text(encoding="utf-8")).get("biblioteca", "nao-configurada") if config.exists() else "nao-configurada")
    if not base.is_dir():
        print(f"Biblioteca não encontrada ({base}).", file=sys.stderr)
        return 2
    livros = sorted(p for p in base.rglob("*.pdf") if re.search(a.livros, p.relative_to(base).as_posix(), re.I))
    if not livros:
        print("Nenhum livro casa com essa expressão.")
        return 1
    if not a.termo and not a.pagina:
        print("\n".join(p.relative_to(base).as_posix() for p in livros))
        return 0

    fim, achou = time.monotonic() + LIMITE_DE_SEGUNDOS, False
    for i, livro in enumerate(livros):
        if time.monotonic() > fim:
            print(f"Tempo esgotado. Faltaram {len(livros) - i} livros: " + "; ".join(p.name for p in livros[i:i + 10]))
            break
        try:
            if a.pagina:
                de, _, ate = a.pagina.partition("-")
                for n, texto in paginas(livro):
                    if int(de) <= n <= int(ate or de):
                        achou = True
                        print(f"## {livro.name}, p. {n} do PDF\n{texto}\n")
                continue
            achados, lidos = procurar(paginas(livro), a.termo, a.perto)
        except Exception as erro:  # um PDF estragado não pode derrubar a busca
            print(f"## {livro.name}: não abriu ({type(erro).__name__})")
            continue
        if lidos < 500:
            print(f"## {livro.name}: sem texto, parece digitalizado como imagem")
            continue
        achou = achou or bool(achados)
        print(f"## {livro.name}: {len(achados)} páginas" + (f" ({', '.join(str(n) for n, _ in achados[:20])})" if achados else ""))
        for n, trecho in achados[:LIMITE_DE_ACERTOS]:
            print(f"- p. {n} do PDF: …{trecho}…")
    return 0 if achou else 1


if __name__ == "__main__":
    sys.exit(main())
