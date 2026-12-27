"""Conversão mecânica de uma nota do Digital Garden (obsidian-estudos) para o Quartz v5.

Faz só o que é regra fixa; o julgamento (texto, descrição, estrutura, wikilinks) é do agente.
  - remove propriedades dg-*; mantém as demais
  - gera title (H1 ou nome do arquivo), date (último commit no vault antigo) e draft: true
  - move tags soltas no corpo (#Tag/Sub) para o frontmatter, normalizadas
  - copia imagens de ![[img.png]] para --imagens (padrão content/assets/images/), sem sobrescrever
  - marca blocos ```dataview com um callout para o agente substituir por tabela estática
  - lista os wikilinks e diz se o destino existe no site ou entre os rascunhos da curadoria

Uso:
  python scripts/curadoria/dg_para_quartz.py --antigo C:/Users/jocil/github/obsidian-estudos \
      --origem "23-Inteligencia-Artificial/Langchain.md" --destino "content/notas/Inteligencia Artificial" \
      [--conteudo content] [--dry-run]
Imprime um JSON com o relatório da conversão.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

import yaml

FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?", re.S)
CODIGO = re.compile(r"```.*?```", re.S)
TAG_CORPO = re.compile(r"(?<![\w&/#])#([A-Za-zÀ-ÿ][\w/À-ÿ-]*)")
IMG = re.compile(r"!\[\[([^\]|#]+\.(?:png|jpe?g|gif|svg|webp))(?:\|[^\]]*)?\]\]", re.I)
WIKI = re.compile(r"(?<!!)\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")


def sem_acento(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def norm_tag(t: str) -> str:
    return "/".join(re.sub(r"[^a-z0-9-]+", "-", sem_acento(p).lower()).strip("-") for p in t.split("/"))


def data_git(raiz: Path, rel: str) -> str | None:
    try:
        out = subprocess.run(["git", "-C", str(raiz), "log", "-1", "--format=%as", "--", rel],
                             capture_output=True, text=True, check=True).stdout.strip()
        return out or None
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--antigo", type=Path, required=True)
    ap.add_argument("--origem", required=True, help="caminho relativo ao vault antigo")
    ap.add_argument("--destino", type=Path, required=True, help="pasta de destino")
    ap.add_argument("--conteudo", type=Path, default=Path("content"))
    ap.add_argument("--imagens", type=Path, default=None,
                    help="pasta para as imagens (padrão: <conteudo>/assets/images)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    src = a.antigo / a.origem
    texto = src.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    m = FM.match(texto)
    meta = (yaml.safe_load(m.group(1)) or {}) if m else {}
    corpo = texto[m.end():] if m else texto
    meta = {k: v for k, v in meta.items() if not str(k).startswith("dg-")}

    # Tags soltas fora de blocos de código; linhas que só têm tags são removidas.
    sem_codigo = CODIGO.sub("", corpo)
    tags_corpo = {norm_tag(t) for t in TAG_CORPO.findall(sem_codigo)}
    corpo = re.sub(r"^(?:\s*#[A-Za-zÀ-ÿ][\w/À-ÿ-]*\s*)+$\n?", "", corpo, flags=re.M)
    antigas = meta.get("tags") or []
    antigas = [antigas] if isinstance(antigas, str) else antigas
    tags = sorted({norm_tag(str(t)) for t in antigas} | tags_corpo)

    h1 = re.search(r"^#\s+(.+)$", corpo, re.M)
    titulo = meta.get("title") or (h1.group(1).strip() if h1 else src.stem)
    if h1 and h1.group(1).strip() == titulo:  # o Quartz já mostra o título
        corpo = corpo.replace(h1.group(0) + "\n", "", 1)

    corpo = re.sub(r"```dataview\n", "> [!warning] Dataview não roda no Quartz: substituir por tabela estática\n\n```dataview\n", corpo)

    novo_meta = {
        "title": titulo,
        "date": str(meta.get("date") or data_git(a.antigo, a.origem) or ""),
        "draft": True,
        "tags": tags,
        "description": meta.get("description", ""),
        **{k: v for k, v in meta.items() if k not in {"title", "date", "draft", "tags", "description"}},
        "migrado_de": a.origem,
    }

    # Imagens: procura o arquivo em qualquer lugar do vault antigo.
    imagens, faltando = [], []
    destino_img = a.imagens or (a.conteudo / "assets" / "images")
    for nome in sorted(set(IMG.findall(corpo))):
        achados = [p for p in a.antigo.rglob(Path(nome).name) if ".trash" not in p.parts]
        if not achados:
            faltando.append(nome)
            continue
        alvo = destino_img / achados[0].name
        imagens.append({"imagem": nome, "copiada_para": alvo.as_posix(), "ja_existia": alvo.exists()})
        if not a.dry_run and not alvo.exists():
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(achados[0], alvo)

    existentes = {p.stem.lower() for p in a.conteudo.rglob("*.md") if "private" not in p.parts}
    existentes |= {p.stem.lower() for p in (a.conteudo / "private" / "claude" / "curadoria" / "rascunhos").rglob("*.md")}
    links = sorted(set(l.strip() for l in WIKI.findall(corpo)))
    links_rel = [{"link": l, "existe_no_site": Path(l).stem.lower() in existentes} for l in links]

    saida = a.destino / src.name
    final = "---\n" + yaml.safe_dump(novo_meta, allow_unicode=True, sort_keys=False) + "---\n\n" + corpo.lstrip()
    relatorio = {
        "origem": a.origem, "saida": saida.as_posix(), "ja_existe_saida": saida.exists(),
        "titulo": titulo, "tags": tags, "imagens": imagens, "imagens_faltando": faltando,
        "wikilinks": links_rel, "dataview": corpo.count("```dataview"),
        "dry_run": a.dry_run,
    }
    if not a.dry_run:
        if saida.exists():
            relatorio["erro"] = "destino já existe; nada gravado"
        else:
            saida.parent.mkdir(parents=True, exist_ok=True)
            saida.write_text(final, encoding="utf-8")
    print(json.dumps(relatorio, ensure_ascii=False, indent=1))
    return 1 if "erro" in relatorio else 0


if __name__ == "__main__":
    sys.exit(main())
