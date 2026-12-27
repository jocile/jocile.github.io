"""Padroniza as tags das notas de content/ (menos gemini-scribe): minúsculas, sem acento e em area/subarea.

    python -X utf8 scripts/curadoria/padronizar_tags.py            # mostra, sem gravar
    python -X utf8 scripts/curadoria/padronizar_tags.py --gravar   # grava nas públicas
    python -X utf8 scripts/curadoria/padronizar_tags.py <nota ou pasta> --notas   # só o rascunho

Também avisa, sem corrigir, a nota sem a tag do assunto da pasta (ver ASSUNTOS): o ranking da
página "Top 10 tópicos" conta pelo primeiro segmento da tag.

Muda só as linhas das tags. Nota que difere apenas em maiúsculas fica como está: o Quartz e o
Obsidian já tratam "Python" e "python" como a mesma tag.
"""
import argparse
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

# Vale para a tag e para as subtags dela; o prefixo mais longo ganha.
TROCAS = {
    # grafia e plural
    "exercicio": "exercicios",
    "estrutura-de-dados": "estruturas-de-dados",
    "metodologia-ativa": "metodologias-ativas",
    "projeto": "projetos",
    # hierarquia
    "programador": "programacao",
    "programador/python": "python",
    "sqlite": "banco-de-dados/sqlite",
    "sql": "banco-de-dados/sql",
    "postgresql": "banco-de-dados/postgresql",
    "supabase": "banco-de-dados/supabase",
    "portugol": "logica/portugol",
    **{t: f"python/{t}" for t in (
        "flask", "bottle", "pandas", "pytest", "tkinter", "pyinstaller", "pathlib",
        "dataclasses", "seaborn", "ambiente-virtual", "pythonanywhere")},
    **{t: f"webdesign/{t}" for t in ("css", "html", "bootstrap", "flexbox", "cores")},
}
# Restos de conversão, que não dizem o assunto da nota.
LIXO = {"fff88f", "querytoserialize", "markitdown-converted", "gemini-scribeproject", "clippings"}

# A pasta é indício do assunto. Vale também para rascunhos, que repetem o caminho da nota.
ASSUNTOS = {
    "notas/Python/": "python",
    "teologia/": "teologia",
    "notas/Inteligencia Artificial/": "inteligencia-artificial",
    "notas/Logica-de-Programacao/": "logica",
    "notas/Web designer/": "webdesign",
    "notas/Metodologias-Didaticas/": "didatica",
}
# Decididas pelo autor: estão na pasta, mas são só de banco de dados.
SEM_ASSUNTO_DA_PASTA = {"Consultas SQL.md", "Editores de Banco de Dados online.md"}

FRONTMATTER = re.compile(r"\A\ufeff?---\r?\n(.*?)^---[ \t]*\r?$", re.S | re.M)
TAGS = re.compile(r"^tags:[ \t]*(?:\[(?P<linha>[^\]\n]*)\][ \t]*\r?\n|\r?\n(?P<lista>(?:[ \t]*-[^\n]*\n)*))", re.M)
TAG_NO_CORPO = re.compile(r"(?<![\w/#&(\[])#([^\W\d_][\w-]*(?:/[\w-]+)*)")
CERCA = re.compile(r"^\s*(?:>\s*)*(```|~~~)")


def nova_tag(tag: str) -> str | None:
    """A tag padronizada, ou None se for lixo."""
    limpa = "".join(c for c in unicodedata.normalize("NFD", tag.strip().lstrip("#").lower())
                    if not unicodedata.combining(c))
    partes = [p.strip() for p in limpa.split("/") if p.strip()]  # "poo /" vira "poo"
    limpa = "/".join(partes)
    if limpa in LIXO:
        return None
    for n in range(len(partes), 0, -1):
        prefixo = "/".join(partes[:n])
        if prefixo in TROCAS:
            return "/".join([TROCAS[prefixo], *partes[n:]])
    return limpa


def _novas(tags: list[str]) -> list[str]:
    return list(dict.fromkeys(n for n in map(nova_tag, tags) if n))


def _mudou(tag: str) -> bool:
    return nova_tag(tag) != tag.strip().lstrip("#").lower()


def padronizar(texto: str) -> tuple[str, list[tuple[str, str | None]]]:
    """Devolve o texto novo e as trocas feitas."""
    trocas: list[tuple[str, str | None]] = []
    fm = FRONTMATTER.match(texto)
    inicio = fm.end() if fm else 0
    cabeca, corpo = texto[:inicio], texto[inicio:]

    bloco = TAGS.search(cabeca)
    if bloco:
        nl = "\r\n" if "\r\n" in bloco[0] else "\n"
        if bloco["linha"] is not None:
            velhas = [t.strip().strip("'\"") for t in bloco["linha"].split(",") if t.strip()]
        else:
            linhas = [l.strip()[1:].strip().strip("'\"") for l in bloco["lista"].splitlines()]
            velhas = [t for t in linhas if t]
        if any(map(_mudou, velhas)):
            trocas += [(t, nova_tag(t)) for t in velhas if _mudou(t)]
            novas = _novas(velhas)
            if bloco["linha"] is not None:
                troca = f"tags: [{', '.join(novas)}]{nl}"
            else:
                recuo = re.match(r"[ \t]*", bloco["lista"])[0]
                troca = f"tags:{nl}" + "".join(f"{recuo}- {t}{nl}" for t in novas)
            cabeca = cabeca[:bloco.start()] + troca + cabeca[bloco.end():]

    # no corpo, só tags hierárquicas: "#algo" solto pode ser cor, âncora ou comentário
    def no_corpo(m: re.Match) -> str:
        if "/" not in m[1] or not _mudou(m[1]) or nova_tag(m[1]) is None:
            return m[0]
        trocas.append((m[1], nova_tag(m[1])))
        return f"#{nova_tag(m[1])}"

    dentro, linhas = False, corpo.splitlines(keepends=True)
    for i, linha in enumerate(linhas):
        if CERCA.match(linha):
            dentro = not dentro
        elif not dentro and "`" not in linha and "http" not in linha and "[[" not in linha:
            linhas[i] = TAG_NO_CORPO.sub(no_corpo, linha)
    return cabeca + "".join(linhas), trocas


def ler_tags(texto: str) -> list[str]:
    fm = FRONTMATTER.match(texto)
    bloco = TAGS.search(fm[0]) if fm else None
    if not bloco:
        return []
    if bloco["linha"] is not None:
        crus = bloco["linha"].split(",")
    else:
        crus = [l.strip()[1:] for l in bloco["lista"].splitlines()]
    return [t for t in (c.strip().strip("'\"") for c in crus) if t]


def assunto_que_falta(caminho: str, texto: str) -> str | None:
    """A tag do assunto da pasta, se a nota não a tiver."""
    nome = caminho.rsplit("/", 1)[-1]
    if nome == "index.md" or nome.endswith(".excalidraw.md") or nome in SEM_ASSUNTO_DA_PASTA:
        return None
    assunto = next((a for pasta, a in ASSUNTOS.items() if f"/{pasta}" in f"/{caminho}"), None)
    raizes = {(nova_tag(t) or "").split("/")[0] for t in ler_tags(texto)}
    return assunto if assunto and assunto not in raizes else None


def listar(caminhos: list[Path]) -> list[Path]:
    """Notas dos caminhos pedidos; sem nenhum, content/ inteira, incluindo private/."""
    notas = set()
    for c in caminhos or [Path("content")]:
        if not c.is_dir():
            notas.add(c)
            continue
        for n in c.rglob("*.md"):
            dentro = n.relative_to(c).parts
            # gemini-scribe é só arquivo; pastas com ponto (.trash, .obsidian) não têm notas
            if "gemini-scribe" not in dentro and not any(p.startswith(".") for p in dentro):
                notas.add(n)
    return sorted(notas)


def pode_gravar(nota: Path, caminhos: list[Path]) -> bool:
    """A conferência lê private/, mas só grava lá quando o caminho pedido já está dentro dela."""
    return "private" not in nota.parts or any("private" in c.resolve().parts for c in caminhos)


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("caminhos", nargs="*", type=Path, help="notas ou pastas; sem nada, content/ inteira")
    a.add_argument("--gravar", action="store_true")
    a.add_argument("--notas", action="store_true", help="lista também cada nota")
    args = a.parse_args()
    for c in args.caminhos:
        if not c.exists():
            a.error(f"não encontrei {c}")
    total, gravadas, conta, faltam = 0, 0, Counter(), []
    for arquivo in listar(args.caminhos):
        velho = arquivo.read_bytes().decode("utf8")
        if falta := assunto_que_falta(arquivo.as_posix(), velho):
            faltam.append(f"FALTA {falta}: {arquivo.as_posix()}")
        novo, trocas = padronizar(velho)
        if not trocas:
            continue
        total += 1
        conta.update((v.lower(), n) for v, n in trocas)
        if args.notas:
            print(arquivo.as_posix(), "|", ", ".join(f"{v} → {n or '(sai)'}" for v, n in trocas))
        if args.gravar and pode_gravar(arquivo, args.caminhos):
            arquivo.write_bytes(novo.encode("utf8"))
            gravadas += 1
    for (v, n), q in sorted(conta.items()):
        print(f"{q:4}  {v} → {n or '(sai)'}")
    print(f"{gravadas} de {total} notas gravadas" if args.gravar else f"{total} notas a mudar (use --gravar)")
    if args.gravar and gravadas < total:
        print("as de private/ não foram gravadas: indique a nota ou a pasta de lá para gravar")
    print("\n".join(faltam) if faltam else "nenhuma nota sem a tag do assunto da pasta")
    return 0


if __name__ == "__main__":
    sys.exit(main())
