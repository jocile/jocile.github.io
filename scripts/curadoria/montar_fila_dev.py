"""Monta (ou atualiza) a fila de projetos do agente curador-dev.

Cruza três fontes, sempre só lendo:
  - as notas de projetos do site (links para github.com/<usuario>/<repo>)
  - os repositórios do usuário no GitHub (gh api graphql)
  - os clones locais (pastas com .git cujo remoto origin é do usuário)
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

NIVEIS_CLONES = 4


def links_das_notas(pasta: Path, usuario: str) -> dict[str, list[str]]:
    """Repositório em minúsculas -> notas que o citam."""
    padrao = re.compile(rf"github\.com/{re.escape(usuario)}/([\w.-]+)", re.I)
    achados: dict[str, list[str]] = {}
    for nota in sorted(pasta.glob("*.md")):
        for nome in padrao.findall(nota.read_text(encoding="utf-8", errors="replace")):
            nome = nome.lower().rstrip(".").removesuffix(".git")
            if nome and nota.name not in achados.setdefault(nome, []):
                achados[nome].append(nota.name)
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
