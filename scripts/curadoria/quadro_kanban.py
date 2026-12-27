"""Gera o quadro Kanban das filas dos curadores, para o plugin Kanban do Obsidian.

Uso: python -X utf8 scripts/curadoria/quadro_kanban.py [--privado content/private/claude] [--site .]
O quadro é só para ver: a fonte da verdade são os fila.json, e a próxima execução escreve por cima.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

from freio import LIMITE_DE_ITENS, eh_teologia

RAIZ = Path(__file__).resolve().parents[2]
PROJETOS_A_FAZER, NOTAS_A_FAZER, ULTIMOS_PRONTOS = 2, 3, 5
# Opções só deste quadro (as globais do plugin não mudam): sem caixas nem botões de edição, porque ele é gerado.
CONFIG = {"kanban-plugin": "board", "lane-width": 290, "show-checkboxes": False, "show-add-list": False, "show-archive-all": False,
          "move-dates": False, "move-tags": False}


def nome(item: dict) -> str:
    if item["id"].startswith("repo:") and "/" in item["id"]:  # repositório de outra conta: "conta/nome"
        return item["id"].removeprefix("repo:")
    texto = item.get("titulo") or item.get("nome") or PurePosixPath(item.get("origem") or item["id"]).stem
    return re.sub(r"[\[\]|#\s]+", " ", texto).strip()


def cartao(item: dict, pasta: str) -> str:
    relatorio = f" · [[{pasta}/diario/{item['lote']}|relatório]]" if item.get("lote") else ""
    return f"**{nome(item)}**{relatorio}"


def plural(n: int, um: str, varios: str) -> str:
    return f"{n} {um if n == 1 else varios}"


def montar(notas: list[dict], projetos: list[dict], publicar: list[str]) -> str:
    def com(itens: list[dict], *status: str) -> list[dict]:
        return [i for i in itens if i["status"] in status]

    dev, site = "curadoria-dev", "curadoria"
    p_fila, n_fila = com(projetos, "pendente"), com(notas, "pendente")
    p_proximos = [i for i in p_fila if i.get("fase") == "analisar"][:PROJETOS_A_FAZER]
    # Mesma ordem do curador-notas: primeiro as que o usuário propôs, depois as que já eram publicadas.
    n_proximos = sorted((i for i in n_fila if i.get("proposta")), key=lambda i: i["proposta"])
    n_proximos += [i for i in n_fila if not i.get("proposta") and i.get("fase") == "migrar-publicada" and not eh_teologia(i)]
    a_fazer = [f"**{nome(i)}** · projeto" for i in p_proximos] + [f"**{nome(i)}** · nota" for i in n_proximos[:NOTAS_A_FAZER]]
    if p_fila or n_fila:
        a_fazer.append(f"Na fila: {plural(len(p_fila), 'projeto', 'projetos')} e {plural(len(n_fila), 'nota', 'notas')}")

    esperando = com(notas, "aguardando-voce")
    revisar_notas = [cartao(i, site) for i in esperando if not eh_teologia(i)]
    revisar_teologia = [cartao(i, site) for i in esperando if eh_teologia(i)]
    if triagem := com(notas, "em-triagem"):
        ultimo = max(triagem, key=lambda i: i.get("lote") or "")
        link = f" · [[{site}/diario/{ultimo['lote']}|relatório]]" if ultimo.get("lote") else ""
        revisar_notas.append(f"**Triagem:** {plural(len(triagem), 'título', 'títulos')}{link}")

    a_publicar = [f"{cartao(i, dev)} · PR aberto" for i in com(projetos, "pr-aberto")]
    if publicar:
        a_publicar.insert(0, f"**{plural(len(publicar), 'nota', 'notas')} do site sem push:** {', '.join(publicar)}")

    feitos = [(i.get("lote") or "", cartao(i, dev)) for i in com(projetos, "concluida")]
    feitos += [(i.get("lote") or "", cartao(i, site)) for i in com(notas, "aprovada")]
    feitos.sort(key=lambda f: f[0], reverse=True)
    pronto = [c for _, c in feitos[:ULTIMOS_PRONTOS]]
    if len(feitos) > ULTIMOS_PRONTOS:
        pronto.append(f"{len(feitos)} no total")

    colunas = [("A fazer", a_fazer), (f"Revisar projetos ({LIMITE_DE_ITENS})", [cartao(i, dev) for i in com(projetos, "aguardando-voce")]),
               (f"Revisar notas ({LIMITE_DE_ITENS})", revisar_notas), (f"Revisar teologia ({LIMITE_DE_ITENS})", revisar_teologia),
               ("Publicar", a_publicar), ("Pronto", pronto)]
    return quadro("Kanban das notas e projetos", colunas)


def quadro(titulo_da_nota: str, colunas: list[tuple[str, list[str]]]) -> str:
    """Nota no formato do plugin. "Coluna (5)" vira limite de 5 cartões."""
    corpo = "\n\n\n".join(f"## {titulo}\n\n" + "\n".join(f"- [ ] {c}" for c in cartoes) for titulo, cartoes in colunas)
    return (f"---\n\nkanban-plugin: board\ntitle: {titulo_da_nota}\ndraft: true\n\n---\n\n" + corpo +
            f"\n\n\n\n\n%% kanban:settings\n```\n{json.dumps(CONFIG)}\n```\n%%\n")


def sem_push(site: Path) -> list[str]:
    """Notas de content/ com commit local que ainda não foram ao site. Sem git ou sem remoto, lista vazia."""
    r = subprocess.run(["git", "-C", str(site), "-c", "core.quotepath=false", "diff", "--name-only", "@{u}...HEAD", "--", "content"],
                       capture_output=True, encoding="utf-8", errors="replace")
    if r.returncode:
        return []
    caminhos = [PurePosixPath(linha) for linha in r.stdout.splitlines()]
    return sorted(c.stem for c in caminhos if c.suffix == ".md" and c.stem != "index")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--privado", type=Path, default=RAIZ / "content" / "private" / "claude")
    ap.add_argument("--site", type=Path, default=RAIZ)
    a = ap.parse_args(argv)
    try:
        notas, projetos = (json.loads(f.read_text(encoding="utf-8"))["itens"] if f.exists() else []
                           for f in (a.privado / "curadoria" / "fila.json", a.privado / "curadoria-dev" / "fila.json"))
        texto = montar(notas, projetos, sem_push(a.site))
    except (OSError, ValueError, KeyError) as erro:
        print(f"Quadro não atualizado: {erro!r}", file=sys.stderr)
        return 1
    destino = a.privado / "scrum" / "Kanban.md"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8", newline="\n")
    print(f"Quadro gravado em {destino}")
    if (a.privado / "carreira").is_dir():
        import quadro_cursos  # aqui dentro porque ele importa este módulo

        quadro_cursos.gravar(a.privado, a.site)  # falha dele não derruba o quadro das filas
    return 0


if __name__ == "__main__":
    sys.exit(main())
