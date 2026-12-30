"""Gera o quadro Kanban dos cursos, para o plugin Kanban do Obsidian.

Uso: python -X utf8 scripts/curadoria/quadro_cursos.py [--privado content/private/claude] [--site .]
O quadro é só para ver. Fontes: a tabela "Prioridades" do plano de carreira, as notas de content/Formacao
e as decisões sem marca nos relatórios do mentor. O quadro_kanban.py também chama este script.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from quadro_kanban import RAIZ, ULTIMOS_PRONTOS, quadro

PLANO = Path("carreira") / "Plano de carreira.md"


def propriedades(texto: str) -> dict[str, str]:
    """Linhas "chave: valor" do frontmatter; listas ficam de fora."""
    partes = texto.split("---\n", 2)
    if len(partes) < 3 or partes[0].strip():
        return {}
    return {c: v.strip().strip("\"'") for c, v in re.findall(r"^([\w-]+):[ \t]*(.*)$", partes[1], re.M)}


def ler_cursos(site: Path) -> dict[str, dict[str, str]]:
    notas = {f.stem: propriedades(f.read_text(encoding="utf-8")) for f in sorted((site / "content" / "Formacao").rglob("*.md"))}
    return {nome: p for nome, p in notas.items() if p.get("status")}


def progresso(p: dict[str, str]) -> str:
    return f" · {p['aulas-feitas']} de {p['aulas-total']}" if p.get("aulas-feitas") and p.get("aulas-total") else ""


def fracao(p: dict[str, str]) -> float:
    try:
        return int(p["aulas-feitas"]) / int(p["aulas-total"])
    except (KeyError, ValueError, ZeroDivisionError):
        return 0.0


def tabela_prioridades(plano: str) -> str:
    secao = re.search(r"^## Prioridades\n(.*?)(?=^## |^> \[!|\Z)", plano, re.M | re.S)
    return secao[1] if secao else ""


def ignoradas(plano: str) -> list[str]:
    """Linhas da tabela com rótulo fora do combinado: não entram em nenhuma coluna do quadro."""
    linhas = [linha for linha in tabela_prioridades(plano).splitlines() if linha.startswith("|")][2:]
    return [linha for linha in linhas if not re.match(r"\| \*\*(Agora|Depois|Em paralelo)[^*]*\*\* \| ", linha)]


def prioridades(plano: str, cursos: dict[str, dict[str, str]]) -> dict[str, list[str]]:
    saida: dict[str, list[str]] = {"Agora": [], "Depois": [], "Em paralelo": []}
    for quando, curso in re.findall(r"^\| \*\*(Agora|Depois|Em paralelo)[^*]*\*\* \| (.*?) (?<!\\)\|", tabela_prioridades(plano), re.M):
        curso = curso.replace("\\|", "|")
        nota = re.search(r"\[\[([^\]|#]+)", curso)
        saida[quando].append(curso + progresso(cursos.get(nota[1].split("/")[-1], {}) if nota else {}))
    return saida


def decisoes(privado: Path) -> list[str]:
    """Itens dos relatórios do mentor com caixas e nenhuma marcada."""
    abertas = []
    for relatorio in sorted((privado / "carreira" / "diario").glob("*.md")):
        for titulo, corpo in re.findall(r"^### (?:\d+\. )?([^\n]+)\n(.*?)(?=^#{2,3} |\Z)", relatorio.read_text(encoding="utf-8"), re.M | re.S):
            if "- [ ]" in corpo and "[x]" not in corpo.lower():
                abertas.append(f"**{titulo.strip()}** · [[carreira/diario/{relatorio.stem}|relatório]]")
    return abertas


def montar(privado: Path, site: Path) -> str:
    cursos = ler_cursos(site)
    vez = prioridades((privado / PLANO).read_text(encoding="utf-8"), cursos)

    def cartao(nome: str) -> str:
        titulo = cursos[nome].get("title") or nome
        return (f"[[{nome}]]" if titulo == nome else f"[[{nome}|{titulo}]]") + progresso(cursos[nome])

    def com(status: str) -> list[str]:
        return [nome for nome, p in cursos.items() if status in p["status"]]

    pausados = sorted(com("Pausado"), key=lambda n: fracao(cursos[n]), reverse=True)
    feitos = sorted(com("Concluído"), key=lambda n: cursos[n].get("finished", ""), reverse=True)
    pronto = [cartao(n) for n in feitos[:ULTIMOS_PRONTOS]]
    if len(feitos) > ULTIMOS_PRONTOS:
        pronto.append(f"{len(feitos)} no total")
    return quadro("Kanban dos cursos", [
        ("Pausados", [cartao(n) for n in pausados]), ("Depois (3)", vez["Depois"]), ("Agora (1)", vez["Agora"]),
        ("Em paralelo", vez["Em paralelo"]), ("Decidir (3)", decisoes(privado)), ("Pronto", pronto)])


def gravar(privado: Path, site: Path) -> bool:
    try:
        texto = montar(privado, site)
        fora = ignoradas((privado / PLANO).read_text(encoding="utf-8"))
    except (OSError, ValueError) as erro:
        print(f"Quadro dos cursos não atualizado: {erro!r}", file=sys.stderr)
        return False
    destino = privado / "scrum" / "Kanban cursos.md"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8", newline="\n")
    print(f"Quadro gravado em {destino}")
    for linha in fora:
        print(f"Fora do quadro, rótulo desconhecido (use Agora, Depois ou Em paralelo): {linha[:120]}", file=sys.stderr)
    return True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--privado", type=Path, default=RAIZ / "content" / "private" / "claude")
    ap.add_argument("--site", type=Path, default=RAIZ)
    a = ap.parse_args(argv)
    return 0 if gravar(a.privado, a.site) else 1


if __name__ == "__main__":
    sys.exit(main())
