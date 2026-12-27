"""Monta (ou atualiza) a fila de curadoria de notas do jocile.com.

Fases, em ordem de prioridade:
  1. migrar-publicada   – nota com dg-publish: true no vault antigo que ainda não existe no site
  2. migrar-nao-publicada – nota do vault antigo nunca publicada (vai primeiro para proposta privada)
  3. migrar-jekyll      – post das versões antigas do site (Jekyll) que não está no site nem no vault antigo
  4. revisar-existente  – nota já no site (só em PASTAS_REVISAO), ordenada pelos anti-padrões encontrados
  (a fase 5, sugerir notas novas, é decidida pelo agente quando a fila esvazia)

O status de cada item é preservado entre execuções: rodar de novo só acrescenta o que é novo.

Uso:
  python scripts/curadoria/montar_fila.py --antigo C:/Users/jocil/github/obsidian-estudos \
      --novo content --saida content/private/claude/curadoria/fila.json \
      [--jekyll C:/Users/jocil/github/aulas --jekyll ...] [--dry-run]
  python scripts/curadoria/montar_fila.py --sortear --novo content --saida content/private/claude/curadoria/fila.json

--sortear não altera a fila: mostra uma nota publicada do site, ainda não revisada, escolhida ao acaso.
Nota de teologia não é sorteada: é do Esdras (esdras-teologia), que revisa por pasta. A data é a semente, então o resultado é o mesmo em qualquer computador no mesmo dia.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

from freio import eh_teologia

# Pastas do vault antigo que não são conteúdo (ou são privadas por regra do CLAUDE.md).
IGNORAR_ANTIGO = {".git", ".obsidian", ".trash", ".smart-env", "02-Modelos", "04-Anexos",
                  "05-Gemini-scribe", "01-Controles"}
# Pastas do site que não entram na revisão.
IGNORAR_NOVO = {"private", "gemini-scribe", ".obsidian", "assets"}
# Só estas pastas do site passam por revisão (decisão do autor em 22/12/2026).
PASTAS_REVISAO = {"notas", "teologia"}

# Pasta antiga -> (destino sugerido no site, prioridade: menor = antes)
MAPA_PASTAS = {
    "23-Inteligencia-Artificial": ("notas/Inteligencia Artificial", 1),
    "11-Analista-de-IA": ("notas/Inteligencia Artificial", 1),
    "34-Linguagens-de-Programacao": ("notas/{sub}", 2),
    "35-Webdesign": ("notas/Web designer", 3),
    "36-Metodologias-Didaticas": ("notas/Metodologias-Didaticas", 3),
    "32-Formacao": ("Formacao", 4),
    "22-Teologia": ("teologia", 4),
    "30-Recursos": ("notas/{sub}", 5),
    "42-Turmas-Senac-Anteriores": ("turmas/anteriores/{sub}", 6),
    "12-Projetos-de-Software": ("projetos", 6),
    "41-Projetos-Antigos": ("projetos", 7),
    "31-Clipper": ("a-definir", 8),
    "10-Concurso-TJ-CE": ("a-definir", 9),
    "40-Arquivo": ("a-definir", 9),
    "00-Inbox": ("a-definir", 9),
}

FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)


def ler(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


def frontmatter(texto: str) -> str:
    m = FRONTMATTER.match(texto)
    return m.group(1) if m else ""


def notas(raiz: Path, ignorar: set[str]):
    for p in raiz.rglob("*.md"):
        rel = p.relative_to(raiz)
        if rel.parts[0] in ignorar or p.name.endswith(".excalidraw.md"):
            continue
        yield rel, p


def destino(rel: Path) -> tuple[str, int]:
    topo = rel.parts[0] if len(rel.parts) > 1 else ""
    alvo, prio = MAPA_PASTAS.get(topo, ("a-definir", 9))
    sub = rel.parts[1] if len(rel.parts) > 2 else ""
    alvo = alvo.replace("{sub}", sub).rstrip("/") or "a-definir"
    return alvo, prio


def chave(nome: str) -> str:
    """Nome comparável: sem data do Jekyll, acentos, hífens, espaços ou maiúsculas."""
    nome = re.sub(r"^\d{4}-\d{1,2}-\d{1,2}-", "", nome)
    nome = "".join(c for c in unicodedata.normalize("NFD", nome) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "", nome.lower())


def posts_jekyll(raiz: Path):
    """Posts com conteúdo; os que têm external_url são só cartões de link."""
    for p in sorted((raiz / "_posts").rglob("*.md")):
        fm = frontmatter(ler(p))
        if re.search(r"^external_url:", fm, re.M):
            continue
        t = re.search(r"^title:\s*['\"]?(.+?)['\"]?\s*$", fm, re.M)
        yield p, t.group(1) if t else p.stem


def sortear(itens: list[dict], novo: Path, dia: str) -> dict | None:
    # Nota recém-aprovada pelo curador volta à fila como nota do site; não faz sentido sorteá-la.
    ja_vistas = {i["destino"].removeprefix("content/") for i in itens if i.get("destino")}
    candidatas = []
    for i in sorted(itens, key=lambda i: i["id"]):
        if i["fase"] != "revisar-existente" or i["status"] != "pendente" or i["origem"] in ja_vistas:
            continue
        if eh_teologia(i):
            continue
        # O que é cópia se reescreve por pasta (triagem_origem.py).
        if (i.get("origem_perguntada") or i.get("origem_texto")) and i.get("origem_texto") != "minha":
            continue
        p = novo / i["origem"]
        if p.exists() and not re.search(r"^draft:\s*['\"]?true", frontmatter(ler(p)), re.M):
            candidatas.append(i)
    return random.Random(dia).choice(candidatas) if candidatas else None


def anti_padroes(texto: str) -> list[str]:
    """Heurísticas baratas; o julgamento fino é do agente, guiado por perfil-autor.md."""
    fm, achados = frontmatter(texto), []
    corpo = FRONTMATTER.sub("", texto, count=1)
    titulo = re.search(r"^title:\s*['\"]?(.+?)['\"]?\s*$", fm, re.M)
    if titulo and re.fullmatch(r"(?:[A-Z][a-z]+\s?){3,}", titulo.group(1)):
        achados.append("titulo-title-case")
    if re.search(r"^description:.*(…|\.\.\.)\s*$", fm, re.M):
        achados.append("descricao-cortada")
    if not re.search(r"^description:", fm, re.M):
        achados.append("sem-descricao")
    if re.search(r"^#{3,}\s+\d", corpo, re.M) and not re.search(r"^##\s", corpo, re.M):
        achados.append("cabecalhos-herdados")
    if re.search(r"\(\d{1,2}:\d{2}(?:-\d{1,2}:\d{2})?\)", corpo):
        achados.append("minutagem-de-video")
    if "```" not in corpo and "> [!" not in corpo and len(corpo) > 1500:
        achados.append("sem-exemplo-nem-callout")
    if re.search(r"^#[A-Za-zÀ-ú][\w/-]+", corpo, re.M):
        achados.append("tags-no-corpo")
    if len(corpo.strip()) < 400:
        achados.append("nota-curta")
    return achados


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--antigo", type=Path)
    ap.add_argument("--novo", type=Path, required=True)
    ap.add_argument("--saida", type=Path, required=True)
    ap.add_argument("--jekyll", type=Path, action="append", default=[], help="raiz de um site Jekyll antigo; repetível")
    ap.add_argument("--sortear", action="store_true", help="só mostra uma nota atual ao acaso")
    ap.add_argument("--dia", default=date.today().isoformat(), help="semente do sorteio (padrão: hoje)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    if a.sortear:
        item = sortear(json.loads(ler(a.saida))["itens"], a.novo, a.dia)
        print(json.dumps(item, ensure_ascii=False, indent=1))
        return 0 if item else 1
    if not a.antigo:
        ap.error("--antigo é obrigatório (exceto com --sortear)")

    existentes = {p.stem.lower() for _, p in notas(a.novo, IGNORAR_NOVO)}
    anterior = json.loads(ler(a.saida)) if a.saida.exists() else {"itens": []}
    # Revisões fora de PASTAS_REVISAO que ninguém começou saem da fila; as já trabalhadas ficam.
    por_id = {i["id"]: i for i in anterior["itens"]
              if not (i["fase"] == "revisar-existente" and i["status"] == "pendente" and not i.get("lote")
                      and i["origem"].split("/")[0] not in PASTAS_REVISAO)}
    novos = 0

    def acrescentar(item: dict):
        nonlocal novos
        if item["id"] not in por_id:
            item.update(status="pendente", lote=None, adicionado=date.today().isoformat())
            por_id[item["id"]] = item
            novos += 1
        else:  # atualiza só os campos calculados, preserva status/lote/observações
            for k in ("prioridade", "destino_sugerido", "anti_padroes"):
                if k in item:
                    por_id[item["id"]][k] = item[k]

    for rel, p in notas(a.antigo, IGNORAR_ANTIGO):
        if p.stem.lower() in existentes:
            continue
        publicada = bool(re.search(r"^dg-publish:\s*true", frontmatter(ler(p)), re.M))
        alvo, prio = destino(rel)
        acrescentar({
            "id": f"antigo:{rel.as_posix()}",
            "fase": "migrar-publicada" if publicada else "migrar-nao-publicada",
            "origem": rel.as_posix(),
            "destino_sugerido": alvo,
            "prioridade": (1 if publicada else 2) * 100 + prio,
        })

    # Versões antigas do site: a primeira raiz com o post vence; o que já está no site ou no vault fica de fora.
    vistos = {chave(p.stem) for _, p in notas(a.novo, IGNORAR_NOVO)} | {chave(p.stem) for _, p in notas(a.antigo, IGNORAR_ANTIGO)}
    for raiz in a.jekyll:
        if not (raiz / "_posts").is_dir():
            print(f"aviso: {raiz} não tem _posts nesta máquina; pulado", file=sys.stderr)
            continue
        for p, titulo in posts_jekyll(raiz):
            chaves = {chave(p.stem), chave(titulo)}
            if chaves & vistos:
                continue
            vistos |= chaves
            origem = f"{raiz.name}/{p.relative_to(raiz).as_posix()}"
            acrescentar({
                "id": f"jekyll:{origem}",
                "fase": "migrar-jekyll",
                "origem": origem,
                "titulo": titulo,
                "destino_sugerido": "a-definir",
                "prioridade": 250,
            })

    for rel, p in notas(a.novo, IGNORAR_NOVO):
        if p.name == "index.md" or rel.parts[0] not in PASTAS_REVISAO:
            continue
        achados = anti_padroes(ler(p))
        acrescentar({
            "id": f"site:{rel.as_posix()}",
            "fase": "revisar-existente",
            "origem": rel.as_posix(),
            "anti_padroes": achados,
            "prioridade": 300 + max(0, 9 - len(achados)),
        })

    itens = sorted(por_id.values(), key=lambda i: (i["prioridade"], i["origem"].lower()))
    resumo: dict[str, dict[str, int]] = {}
    for i in itens:
        resumo.setdefault(i["fase"], {}).setdefault(i["status"], 0)
        resumo[i["fase"]][i["status"]] += 1

    print(f"Itens novos nesta execução: {novos}")
    for fase, st in resumo.items():
        print(f"  {fase:22} " + ", ".join(f"{k}: {v}" for k, v in st.items()))
    if a.dry_run:
        print("(dry-run: nada gravado)")
        return 0
    a.saida.parent.mkdir(parents=True, exist_ok=True)
    a.saida.write_text(json.dumps({"atualizado": date.today().isoformat(), "itens": itens},
                                  ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Fila gravada em {a.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
