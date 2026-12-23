"""Monta (ou atualiza) a fila de projetos do agente curador-dev.

Cruza três fontes, sempre só lendo:
  - as notas de projetos do site (links para github.com/<usuario>/<repo>)
  - os repositórios do usuário no GitHub (gh api graphql)
  - os clones locais (pastas com .git cujo remoto origin é do usuário)

O andamento de cada item (status, lote, avaliação...) é preservado entre execuções.
Se o GitHub não responder, a fila existente não é alterada.

Uso:
  python -X utf8 scripts/curadoria/montar_fila_dev.py --usuario USUARIO --projetos content/projetos \\
      --clones PASTA_DOS_CLONES --saida FILA.json [--exercicios OUTRO_USUARIO ...] [--excluir REPO ...] [--dry-run]

--usuario é a conta principal; --exercicios, contas só de exercícios de aula (não precisam de nota em projetos).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

NIVEIS_CLONES = 4
PALAVRAS_GENERICAS = {"projeto", "meu", "meus", "de", "do", "da", "com", "old"}
# Linguagens usadas nas turmas atuais: estes projetos são analisados antes.
LINGUAGENS_DE_AULA = {"Python", "Jupyter Notebook", "HTML", "CSS", "JavaScript", "TypeScript", "PHP", "Blade"}

CONSULTA = """
query($usuario: String!, $endCursor: String) {
  user(login: $usuario) {
    repositories(first: 50, after: $endCursor, ownerAffiliations: OWNER) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name isFork isPrivate description pushedAt homepageUrl
        primaryLanguage { name }
        licenseInfo { key }
        repositoryTopics(first: 20) { nodes { topic { name } } }
        object(expression: "HEAD:") { ... on Tree { entries { name object { ... on Blob { byteSize } } } } }
      }
    }
  }
}
"""


def links_das_notas(pasta: Path, usuario: str) -> dict[str, list[str]]:
    """Repositório em minúsculas -> notas que o citam."""
    padrao = re.compile(rf"github\.com/{re.escape(usuario)}/([\w.-]+)", re.I)
    achados: dict[str, list[str]] = {}
    for nota in sorted(pasta.rglob("*.md"), key=lambda n: (len(n.parts), n)):  # categorias antes das notas
        relativo = nota.relative_to(pasta).as_posix()
        for nome in padrao.findall(nota.read_text(encoding="utf-8", errors="replace")):
            nome = nome.lower().rstrip(".").removesuffix(".git")
            if nome and relativo not in achados.setdefault(nome, []):
                achados[nome].append(relativo)
    return achados


def normalizar_repo(no: dict) -> dict:
    """Nó da consulta GraphQL -> campos do inventário."""
    readme = 0
    for entrada in (no["object"] or {}).get("entries", []):  # repositório vazio não tem árvore
        nome = entrada["name"].lower()
        if nome == "readme" or nome.startswith("readme."):
            readme = (entrada["object"] or {}).get("byteSize", 0)
            break
    return {
        "nome": no["name"],
        "fork": no["isFork"],
        "privado": no["isPrivate"],
        "linguagem": (no["primaryLanguage"] or {}).get("name"),
        "push": (no["pushedAt"] or "")[:10],
        "readme_bytes": readme,
        "licenca": (no["licenseInfo"] or {}).get("key"),
        "topics": [t["topic"]["name"] for t in no["repositoryTopics"]["nodes"]],
        "pagina": no["homepageUrl"] or "",
        "descricao": no["description"] or "",
    }


def git(pasta: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(pasta), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else ""


def clones_locais(raiz: Path, usuario: str) -> dict[str, dict]:
    """Repositório em minúsculas -> caminho do clone e quantos arquivos têm alteração pendente."""
    padrao = re.compile(rf"github\.com[/:]{re.escape(usuario)}/([\w.-]+?)(?:\.git)?/?$", re.I)
    clones: dict[str, dict] = {}
    for atual, pastas, arquivos in os.walk(raiz):
        pasta = Path(atual)
        if ".git" in pastas or ".git" in arquivos:
            pastas.clear()  # não procura repositórios dentro de repositórios
            m = padrao.search(git(pasta, "remote", "get-url", "origin").strip())
            if not m:
                continue
            clone = {"caminho": pasta.as_posix(), "pendentes": len(git(pasta, "status", "--porcelain").splitlines())}
            nome = m.group(1).lower()
            # Com dois clones do mesmo repositório, interessa o que tem trabalho não salvo.
            if nome not in clones or clone["pendentes"] > clones[nome]["pendentes"]:
                clones[nome] = clone
        elif len(pasta.relative_to(raiz).parts) >= NIVEIS_CLONES:
            pastas.clear()
        else:
            pastas[:] = sorted(p for p in pastas if p != "node_modules")
    return clones


def repos_do_github(usuario: str) -> list[dict]:
    r = subprocess.run(["gh", "api", "graphql", "--paginate", "-f", f"query={CONSULTA}", "-f", f"usuario={usuario}",
                        "--jq", ".data.user.repositories.nodes[]"],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(f"gh falhou: {r.stderr.strip()}")
    repos = [normalizar_repo(json.loads(linha)) for linha in r.stdout.splitlines() if linha.strip()]
    if not repos:
        raise RuntimeError(f"o GitHub não devolveu nenhum repositório de {usuario}")
    return repos


def classificar(repo: dict) -> tuple[str, int]:
    if repo["fork"]:
        return "triagem-fork", 300
    if repo.get("conta") == "exercicios":
        return "analisar", 150
    return "analisar", 100 if repo["linguagem"] in LINGUAGENS_DE_AULA or repo["pagina"] else 200


def marcar_parecidos(itens: list[dict]) -> None:
    """Liga repositórios com o mesmo nome, sem contar número, separador e palavras genéricas.

    É só uma pista: nome igual não prova que o conteúdo é o mesmo.
    """
    grupos: dict[str, list[dict]] = {}
    for item in itens:
        item.pop("parecidos", None)
        if item["fork"] or item.get("ausente"):
            continue
        palavras = [p for p in re.findall(r"[a-z]+", item["nome"].lower()) if p not in PALAVRAS_GENERICAS]
        if palavras:
            grupos.setdefault("".join(palavras), []).append(item)
    for grupo in grupos.values():
        grupo.sort(key=lambda i: i["push"], reverse=True)
        for item in grupo:
            if len(grupo) > 1:
                item["parecidos"] = [i["id"] for i in grupo if i is not item]


def mesclar(anterior: dict, repos: list[dict], hoje: str) -> dict:
    """Atualiza os campos do inventário e preserva o que o agente gravou em cada item."""
    antigos = {i["id"]: i for i in anterior["itens"]}
    itens = []
    for repo in repos:
        if repo["privado"]:
            continue
        fase, prioridade = classificar(repo)
        dono = f"{repo['dono'].lower()}/" if repo.get("conta") == "exercicios" else ""
        id_ = f"repo:{dono}{repo['nome'].lower()}"
        item = antigos.pop(id_, {"id": id_, "status": "pendente", "lote": None, "adicionado": hoje})
        item = item | repo | {"fase": fase, "prioridade": prioridade}
        item.pop("ausente", None)
        itens.append(item)
    # O que sobrou não está mais na lista: só fica se já houve trabalho nele.
    itens += [i | {"ausente": True} for i in antigos.values() if i["status"] != "pendente" or i.get("lote")]

    marcar_parecidos(itens)

    itens.sort(key=lambda i: i["push"], reverse=True)
    itens.sort(key=lambda i: (i["prioridade"], "", "") if i["prioridade"] < 200
               else (i["prioridade"], i["linguagem"] or "~", i["nome"].lower()))
    return {"atualizado": hoje, "itens": itens, "avisos": []}


def avisos(pasta: Path, usuario: str, repos: list[dict], excluir: set[str],
           links_exercicios: dict[str, list[str]] | None = None) -> list[dict]:
    """Diferenças entre as notas de projetos e a conta principal; os links de exercícios só contam na quantidade."""
    links = links_das_notas(pasta, usuario)
    por_nome = {r["nome"].lower(): r for r in repos}
    achados = []
    for nome, notas in sorted(links.items()):
        if nome not in por_nome:
            achados.append({"tipo": "link-inexistente", "alvo": nome, "notas": notas})
        elif por_nome[nome]["privado"]:
            achados.append({"tipo": "link-privado", "alvo": nome, "notas": notas})
    for nome, repo in sorted(por_nome.items()):
        if not repo["privado"] and nome not in links and nome not in excluir:
            achados.append({"tipo": "sem-nota", "alvo": nome})
    # Um projeto conta para a categoria se está em "Java.md" ou numa nota da pasta "Java/".
    citados = Counter(c for notas in [*links.values(), *(links_exercicios or {}).values()] for c in {n.split("/")[0].removesuffix(".md") + ".md" for n in notas})
    for nota, total in sorted(citados.items()):
        if not (pasta / nota).exists():
            continue
        m = re.search(r"^quantidade:\s*(\d+)", (pasta / nota).read_text(encoding="utf-8", errors="replace"), re.M)
        if m and int(m.group(1)) != total:
            achados.append({"tipo": "quantidade-errada", "alvo": nota, "na_nota": int(m.group(1)), "citados": total})
    return achados


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--usuario", required=True)
    ap.add_argument("--exercicios", action="append", default=[], help="outra conta, só de exercícios; repetível")
    ap.add_argument("--projetos", type=Path, required=True, help="pasta com as notas de projetos")
    ap.add_argument("--clones", type=Path, required=True, help="pasta que contém os clones locais")
    ap.add_argument("--saida", type=Path, required=True)
    ap.add_argument("--excluir", action="append", default=[], help="repositório fora da fila (dono/nome nas contas de exercícios); repetível")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    excluir = {e.lower() for e in a.excluir}

    contas = {a.usuario: "principal"} | {u: "exercicios" for u in a.exercicios}
    try:
        repos = {u: repos_do_github(u) for u in contas}
    except (RuntimeError, OSError) as e:
        print(f"erro: {e}. A fila não foi alterada.", file=sys.stderr)
        return 1
    links = {u: links_das_notas(a.projetos, u) for u in contas}
    na_fila = []
    for u, conta in contas.items():
        clones = clones_locais(a.clones, u)
        na_fila += [r | {"dono": u, "conta": conta, "notas": links[u].get(r["nome"].lower(), []),
                         "clone": clones.get(r["nome"].lower())}
                    for r in repos[u] if (r["nome"] if conta == "principal" else f"{u}/{r['nome']}").lower() not in excluir]
    anterior = json.loads(a.saida.read_text(encoding="utf-8")) if a.saida.exists() else {"itens": []}
    antes = {i["id"] for i in anterior["itens"]}
    fila = mesclar(anterior, na_fila, date.today().isoformat())
    fila["avisos"] = avisos(a.projetos, a.usuario, repos[a.usuario], excluir,
                             {f"{u}/{nome}": notas for u in a.exercicios for nome, notas in links[u].items()})

    print(f"Itens novos nesta execução: {sum(i['id'] not in antes for i in fila['itens'])}")
    for (fase, status), n in sorted(Counter((i["fase"], i["status"]) for i in fila["itens"]).items()):
        print(f"  {fase:13} {status}: {n}")
    for aviso in fila["avisos"]:
        print(f"  aviso {aviso['tipo']}: {aviso['alvo']}")
    if a.dry_run:
        print("(dry-run: nada gravado)")
        return 0
    a.saida.parent.mkdir(parents=True, exist_ok=True)
    temporario = a.saida.with_suffix(".tmp")
    temporario.write_text(json.dumps(fila, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    os.replace(temporario, a.saida)
    print(f"Fila gravada em {a.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
