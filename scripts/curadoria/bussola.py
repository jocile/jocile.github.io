"""Bússola das notas: confere a seção "Conexões" e copia as ligações para as propriedades do K-Plex.

Uso: python -X utf8 scripts/curadoria/bussola.py NOTA_OU_PASTA... [--gravar] [--conteudo content]
     python -X utf8 scripts/curadoria/bussola.py --vazamento
O texto manda: ⬆️ vira Parent, ⬅️ Friend, ➡️ Challenger e ⬇️ Child. Sem --gravar, só mostra o que mudaria.
Saída 1 se houver link sem nota, link para rascunho em nota publicada ou ligação sem motivo.
Nota sem seta em "Conexões" é só avisada: as propriedades dela não mudam.

--vazamento lê as notas públicas e os rascunhos que vão para o site, inteiros, com as propriedades: link para
nota privada mostra o nome dela no site ou no repositório, que é público. O caminho inverso é seguro.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LADOS = {"⬆": "Parent", "⬅": "Friend", "➡": "Challenger", "⬇": "Child"}
FORA = {"private", "gemini-scribe", ".obsidian", ".trash"}
PRIVADAS = {"private", "gemini-scribe"}
RASCUNHOS = "private/claude/curadoria/rascunhos"
FRONTMATTER = re.compile(r"\A---\n(.*?\n)---\n", re.S)
LINK = re.compile(r"\[\[([^\]|#]+)[^\]]*\]\]")
LINK_MD = re.compile(r"\]\(<?((?:\.{0,2}/)*(?:content/)?(?:private|gemini-scribe)/[^)>]*)")
PROPRIEDADES = re.compile(rf"^(?:{'|'.join(LADOS.values())}):[^\n]*\n(?:[ \t]+[^\n]*\n|- [^\n]*\n)*", re.M)


def nome(link: str) -> str:
    return re.sub(r"\.md$", "", link.strip().split("/")[-1]).lower()


def secao(texto: str) -> str:
    sem_codigo = re.sub(r"^```.*?^```|%%.*?%%", "", texto, flags=re.S | re.M)  # nem comentário do Obsidian
    m = re.search(r"^## Conexões[^\n]*\n(.*?)(?=^## |\Z)", sem_codigo, re.S | re.M)
    return m.group(1) if m else ""


def ligacoes(texto: str) -> dict[str, list[str]]:
    """{propriedade: [alvo do link, ...]}, na ordem do texto."""
    achadas: dict[str, list[str]] = {}
    for linha in secao(texto).splitlines():
        if (m := re.match(r"- ([⬆⬅➡⬇])", linha)) and (alvos := [a.strip() for a in LINK.findall(linha)]):
            achadas.setdefault(LADOS[m.group(1)], []).extend(alvos)
    return achadas


def sem_motivo(texto: str) -> list[str]:
    """Linhas da bússola em que, tirados o rótulo e os links, sobram menos de 3 palavras."""
    ruins = []
    for linha in secao(texto).splitlines():
        if re.match(r"- [⬆⬅➡⬇]", linha) and LINK.search(linha):
            resto = LINK.sub("", re.sub(r"^- \S+ \*\*[^*]*\*\*", "", linha))
            if len(re.findall(r"\w+", resto)) < 3:
                ruins.append(linha)
    return ruins


def com_propriedades(texto: str, lados: dict[str, list[str]]) -> str:
    m = FRONTMATTER.match(texto)
    if not m:
        raise ValueError("nota sem frontmatter")
    linhas = ""
    for campo in LADOS.values():
        alvos = lados.get(campo, [])
        if len(alvos) == 1:
            linhas += f'{campo}: "[[{alvos[0]}]]"\n'
        elif alvos:
            linhas += f"{campo}:\n" + "".join(f'  - "[[{a}]]"\n' for a in alvos)
    return f"---\n{PROPRIEDADES.sub('', m.group(1))}{linhas}---\n{texto[m.end():]}"


def rascunho(texto: str) -> bool:
    m = FRONTMATTER.match(texto)
    return bool(m and re.search(r"^draft:\s*['\"]?true", m.group(1), re.M))


def ler(p: Path) -> str:
    return p.read_bytes().decode("utf-8").replace("\r\n", "\n")


def privada(p: Path, conteudo: Path) -> bool:
    """Nota que nunca vai para o site. Os rascunhos da curadoria vão, então contam como públicos."""
    if not p.is_relative_to(conteudo) or p.is_relative_to(conteudo / RASCUNHOS):
        return False
    return bool(PRIVADAS & set(p.relative_to(conteudo).parts))


def indice(conteudo: Path) -> dict[str, list[Path]]:
    notas: dict[str, list[Path]] = {}
    for p in conteudo.rglob("*.md"):
        if not (FORA - PRIVADAS) & set(p.relative_to(conteudo).parts):
            notas.setdefault(p.stem.lower(), []).append(p)
    return notas


def destinos(alvo: str, notas: dict[str, list[Path]], conteudo: Path, de_privada: bool) -> list[Path]:
    """Notas que o link pode abrir. Em nota pública, um caminho que começa em private nunca vale."""
    achadas = notas.get(nome(alvo), [])
    if de_privada:
        return achadas
    if alvo.strip().split("/")[0] in PRIVADAS:
        return []
    return [p for p in achadas if not privada(p, conteudo)]


def vazamentos(conteudo: Path, notas: dict[str, list[Path]]) -> list[str]:
    achados = []
    for p in sorted(p for ps in notas.values() for p in ps if not privada(p, conteudo)):
        texto = ler(p)
        for alvo in LINK.findall(texto):
            alvo = alvo.rstrip("\\")
            existe = notas.get(nome(alvo)) or alvo.strip().split("/")[0] in PRIVADAS
            if existe and not destinos(alvo, notas, conteudo, False):
                achados.append(f"{p.relative_to(conteudo).as_posix()}: [[{alvo}]]")
        achados += [f"{p.relative_to(conteudo).as_posix()}: ({alvo})" for alvo in LINK_MD.findall(texto)]
    return achados


def conferir(nota: Path, notas: dict[str, list[Path]], gravar: bool, conteudo: Path) -> tuple[str, bool]:
    texto = ler(nota)
    lados = ligacoes(texto)
    if not lados:
        return "sem bússola", False
    de_privada = privada(nota.resolve(), conteudo)
    problemas = [f"sem motivo: {linha}" for linha in sem_motivo(texto)]
    for alvo in (a for alvos in lados.values() for a in alvos):
        achadas = destinos(alvo, notas, conteudo, de_privada)
        if not achadas and notas.get(nome(alvo)):
            problemas.append(f"nota privada, declare a ligação do lado dela: {alvo}")
        elif not achadas:
            problemas.append(f"nota não encontrada: {alvo}")
        elif not de_privada and not rascunho(texto) and all(rascunho(ler(d)) for d in achadas):
            problemas.append(f"aponta para rascunho: {alvo}")
    if problemas:
        return "ERRO: " + "; ".join(problemas), True
    novo = com_propriedades(texto, lados)
    # A ordem das propriedades não importa: só o valor de cada uma.
    if sorted(novo.splitlines()) == sorted(texto.splitlines()):
        return "ok", False
    if gravar:
        crlf = b"\r\n" in nota.read_bytes()
        nota.write_bytes((novo.replace("\n", "\r\n") if crlf else novo).encode("utf-8"))
    return "propriedades atualizadas" if gravar else "propriedades diferentes do texto (use --gravar)", False


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("alvos", nargs="*", type=Path)
    ap.add_argument("--vazamento", action="store_true", help="procura link de nota pública para nota privada")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--conteudo", type=Path, default=Path(__file__).resolve().parents[2] / "content")
    a = ap.parse_args(argv)
    if not a.alvos and not a.vazamento:
        ap.error("informe uma nota, uma pasta ou --vazamento")
    conteudo = a.conteudo.resolve()
    notas = indice(conteudo)
    falhou = False
    if a.vazamento:
        achados = vazamentos(conteudo, notas)
        print("\n".join(f"ERRO: nota pública cita nota privada: {x}" for x in achados) or "Nenhuma nota pública cita nota privada.")
        falhou = bool(achados)
    for alvo in a.alvos:
        if not alvo.exists():
            print(f"ERRO: não existe: {alvo}")
            falhou = True
            continue
        for nota in sorted(alvo.rglob("*.md")) if alvo.is_dir() else [alvo]:
            situacao, erro = conferir(nota, notas, a.gravar, conteudo)
            falhou |= erro
            print(f"{nota.name}: {situacao}")
    return int(falhou)


if __name__ == "__main__":
    sys.exit(main())
