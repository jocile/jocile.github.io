"""Conversão mecânica de um post das versões antigas do site (Jekyll/Chirpy) para o Quartz v5.

Faz só o que é regra fixa; o julgamento (texto, descrição, estrutura) é do agente.
  - frontmatter do Quartz: title, date (do nome do arquivo), draft: true, tags normalizadas
  - nome do arquivo de saída = título do post (sem a data do Jekyll)
  - {% post_url X %} e {% include_relative X.md %} -> wikilink para o título do post X
  - {{ site.data.a.b[0].c }} -> valor lido de _data/
  - bloco de citação + {: .prompt-info } -> callout; demais {: ... } são removidos
  - embed do YouTube -> ![](https://www.youtube.com/watch?v=ID)
  - imagens locais (/assets/...) são copiadas para --imagens, sem sobrescrever, e viram ![[img]]
Blocos de código não são alterados. Liquid que sobrar aparece no relatório.

Uso:
  python scripts/curadoria/jekyll_para_quartz.py --raiz C:/Users/jocil/github/aulas \
      --origem "_posts/2022-08-05-Tipos-de-redes.md" --destino content/private/claude/curadoria/rascunhos/notas/Redes \
      --imagens content/private/claude/curadoria/rascunhos/assets [--dry-run]
Imprime um JSON com o relatório da conversão.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml

from dg_para_quartz import FM, WIKI, norm_tag

DATA_NOME = re.compile(r"^(\d{4})-(\d{1,2})-(\d{1,2})-")
CERCA = re.compile(r"(^[ \t]*```.*?^[ \t]*```[ \t]*$)", re.S | re.M)
POST_URL = re.compile(r"\[([^\]]*)\]\(\s*\{%-?\s*post_url\s+(\S+?)\s*-?%\}\s*\)")
INC_REL = re.compile(r"\{%-?\s*include_relative\s+(\S+?)\.md\s*-?%\}")
YOUTUBE = re.compile(r"\{%-?\s*include\s+embed/youtube\.html\s+id=['\"]([^'\"]+)['\"]\s*-?%\}")
SITE_DATA = re.compile(r"\{\{\s*site\.data\.([\w.\[\]-]+)\s*\}\}")
PROMPT = re.compile(r"((?:^>.*\n)+)\{:\s*\.prompt-(\w+)\s*\}", re.M)
ATRIBUTO = re.compile(r"[ \t]*\{:[^}\n]*\}")
IMG_LOCAL = re.compile(r"!\[([^\]]*)\]\((/[^)\s]+)(?:\s+\"[^\"]*\")?\)")
LIQUID = re.compile(r"\{%.*?%\}|\{\{.*?\}\}")
CALLOUT = {"info": "info", "tip": "tip", "warning": "warning", "danger": "danger"}


def ler_post(p: Path) -> tuple[dict, str]:
    texto = p.read_text(encoding="utf-8-sig", errors="replace").replace("\r\n", "\n")
    m = FM.match(texto)
    return ((yaml.safe_load(m.group(1)) or {}), texto[m.end():]) if m else ({}, texto)


def titulo_de(p: Path, meta: dict | None = None) -> str:
    meta = ler_post(p)[0] if meta is None else meta
    return str(meta.get("title") or DATA_NOME.sub("", p.stem).replace("-", " ").capitalize()).strip()


def nome_arquivo(titulo: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r'[\\/:*?"<>|#^\[\]]+', " ", titulo)).strip(" .")


def valor_data(raiz: Path, caminho: str) -> str | None:
    """Resolve 'references.apostilas.redes[2].link' percorrendo pastas, arquivo .yml e chaves."""
    chaves = re.findall(r"[\w-]+", caminho)
    atual: Path | dict | list = raiz / "_data"
    for c in chaves:
        if isinstance(atual, Path):
            yml = atual / f"{c}.yml"
            if yml.exists():
                atual = yaml.safe_load(yml.read_text(encoding="utf-8")) or {}
            elif (atual / c).is_dir():
                atual = atual / c
            else:
                return None
        else:
            try:
                atual = atual[int(c)] if isinstance(atual, list) else atual[c]
            except (KeyError, IndexError, ValueError, TypeError):
                return None
    return None if isinstance(atual, (Path, dict, list)) else str(atual)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, required=True, help="raiz do site Jekyll antigo")
    ap.add_argument("--origem", required=True, help="caminho do post relativo à raiz")
    ap.add_argument("--destino", type=Path, required=True, help="pasta de destino")
    ap.add_argument("--conteudo", type=Path, default=Path("content"))
    ap.add_argument("--imagens", type=Path, required=True, help="pasta para as imagens copiadas")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    src = a.raiz / a.origem
    meta, corpo = ler_post(src)
    titulo = titulo_de(src, meta)
    imagens, faltando = [], []

    def link_post(slug: str, texto: str = "") -> str:
        alvo = src.parent / f"{slug}.md"
        nome = nome_arquivo(titulo_de(alvo)) if alvo.exists() else DATA_NOME.sub("", slug)
        return f"[[{nome}|{texto}]]" if texto and texto != nome else f"[[{nome}]]"

    def imagem(m: re.Match) -> str:
        arq = a.raiz / unquote(m.group(2)).lstrip("/")
        if not arq.is_file():
            faltando.append(m.group(2))
            return m.group(0)
        alvo = a.imagens / arq.name
        conflito = alvo.exists() and alvo.read_bytes() != arq.read_bytes()
        imagens.append({"imagem": m.group(2), "copiada_para": alvo.as_posix(), "conflito_de_nome": conflito})
        if not a.dry_run and not alvo.exists():
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(arq, alvo)
        return f"![[{arq.name}]]"

    def callout(m: re.Match) -> str:
        return f"> [!{CALLOUT.get(m.group(2), 'info')}]\n{m.group(1).rstrip()}"

    def converter(t: str) -> str:
        t = POST_URL.sub(lambda m: link_post(m.group(2), m.group(1)), t)
        t = INC_REL.sub(lambda m: link_post(m.group(1)), t)
        t = YOUTUBE.sub(r"![](https://www.youtube.com/watch?v=\1)", t)
        t = SITE_DATA.sub(lambda m: valor_data(a.raiz, m.group(1)) or m.group(0), t)
        t = PROMPT.sub(callout, t)
        t = IMG_LOCAL.sub(imagem, t)
        return ATRIBUTO.sub("", t)

    partes = CERCA.split(corpo)  # índices ímpares são blocos de código
    partes = [p if i % 2 else converter(p) for i, p in enumerate(partes)]
    corpo = "".join(partes)
    fora_de_codigo = "".join(partes[::2])

    d = DATA_NOME.match(src.name)
    tags = meta.get("tags") or []
    tags = tags.split() if isinstance(tags, str) else tags
    novo_meta = {
        "title": titulo,
        "date": f"{d[1]}-{int(d[2]):02}-{int(d[3]):02}" if d else str(meta.get("date") or "")[:10],
        "draft": True,
        "tags": sorted({norm_tag(str(t)) for t in tags}),
        "description": meta.get("description") or "",
        "migrado_de": f"{a.raiz.name}/{a.origem}",
    }

    existentes = {p.stem.lower() for p in a.conteudo.rglob("*.md") if "private" not in p.parts}
    existentes |= {p.stem.lower() for p in (a.conteudo / "private/claude/curadoria/rascunhos").rglob("*.md")}
    links = sorted({l.strip() for l in WIKI.findall(fora_de_codigo)})

    saida = a.destino / f"{nome_arquivo(titulo)}.md"
    relatorio = {
        "origem": a.origem, "saida": saida.as_posix(), "ja_existe_saida": saida.exists(),
        "titulo": titulo, "categorias": meta.get("categories"), "tags": novo_meta["tags"],
        "imagens": imagens, "imagens_faltando": faltando,
        "wikilinks": [{"link": l, "existe_no_site": l.lower() in existentes} for l in links],
        "liquid_restante": LIQUID.findall(fora_de_codigo),
        "links_internos_antigos": re.findall(r"\]\((/[^)\s]*)", fora_de_codigo),
        "dry_run": a.dry_run,
    }
    if not a.dry_run:
        if saida.exists():
            relatorio["erro"] = "destino já existe; nada gravado"
        else:
            saida.parent.mkdir(parents=True, exist_ok=True)
            saida.write_text("---\n" + yaml.safe_dump(novo_meta, allow_unicode=True, sort_keys=False)
                             + "---\n\n" + corpo.lstrip(), encoding="utf-8")
    print(json.dumps(relatorio, ensure_ascii=False, indent=1))
    return 1 if "erro" in relatorio else 0


if __name__ == "__main__":
    sys.exit(main())
