"""Atualiza content/cursos_senac_sobral.md com os cursos do Senac em Sobral.

Junta os cursos gratuitos (PSG) e os pagos numa nota só, gerada por inteiro.
Não edite a nota à mão: imagens entram por imagens.json e as ligações entre
cursos por sugestoes.json e trilha.json. As turmas do professor ficam em
minhas_turmas.json.

    python scripts/cursos_senac/atualizar.py --simular   # mostra, sem gravar
    python scripts/cursos_senac/atualizar.py             # grava a nota

A nota só é gravada se todas as páginas forem lidas. Requer beautifulsoup4.
"""

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime
from pathlib import Path

from bs4 import BeautifulSoup

PASTA = Path(__file__).resolve().parent
NOTA = PASTA.parents[1] / "content" / "cursos_senac_sobral.md"
ESTADO = PASTA / "estado.json"
IMAGENS = PASTA / "imagens.json"
SUGESTOES = PASTA / "sugestoes.json"
TRILHA = PASTA / "trilha.json"
MINHAS = PASTA / "minhas_turmas.json"
SELO = "👨‍🏫 Com o professor Jocilé"

URL_PAGOS = "https://cursos.ce.senac.br/unidade/senac-sobral/"
URL_PSG = "https://psg.ce.senac.br/oportunidades/"
URL_FILTRO = "https://psg.ce.senac.br/wp-admin/admin-ajax.php"
CIDADE = "sobral"
UNIDADE_PADRAO = "Senac Sobral"  # as outras unidades aparecem no card
SECAO_PSG = "Cursos gratuitos (PSG)"
SECAO_PAGOS = "Cursos pagos"
SECAO_TRILHA = "Trilha em tecnologia"

SIGLAS = {"TI", "IA", "NR", "RH", "UX", "UI", "II", "III", "IV"}
MINUSCULAS = {"a", "à", "ao", "com", "da", "das", "de", "do", "dos", "e", "em", "na", "no", "para"}
VALOR = r"R\$\s*(\d{1,3}(?:\.\d{3})*,\d{2})"


class ErroColeta(Exception):
    """Algo no site não está como esperado; a nota não deve ser gravada."""


# ---------- busca ----------


def baixar(url: str, dados: dict[str, str] | None = None) -> str:
    corpo = urllib.parse.urlencode(dados).encode() if dados else None
    pedido = urllib.request.Request(url, corpo, {"User-Agent": "Mozilla/5.0"})
    for tentativa in range(3):
        try:
            with urllib.request.urlopen(pedido, timeout=30) as resposta:
                return resposta.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError) as erro:
            falha = erro
            time.sleep(1 + tentativa)
    raise ErroColeta(f"Não consegui abrir {url}: {falha}")


# ---------- interpretação do HTML ----------


def ler(html: str) -> BeautifulSoup:
    return BeautifulSoup(html, "html.parser")


def limpo(elemento) -> str:
    return " ".join(elemento.get_text(" ").split()) if elemento else ""


def data_do_texto(texto: str) -> date | None:
    achado = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4}|\d{2})\b", texto or "")
    if not achado:
        return None
    dia, mes, ano = map(int, achado.groups())
    try:
        return date(ano + 2000 if ano < 100 else ano, mes, dia)
    except ValueError:
        return None


def ler_unidades(html: str) -> dict[str, str]:
    """{nome da unidade: código} do filtro do PSG."""
    unidades = {}
    for item in ler(html).select(".filter__item"):
        caixa, rotulo = item.select_one("input"), item.select_one("label")
        if caixa and rotulo:
            unidades[limpo(rotulo)] = caixa["value"]
    if not unidades:
        raise ErroColeta("O filtro de unidades do PSG não foi encontrado.")
    return unidades


def ler_cartoes_psg(html: str) -> list[dict[str, str]]:
    cartoes = []
    for caixa in ler(html).select(".opportunities__box"):
        link = caixa.select_one('a[href*="/oportunidade/"]')
        titulo = limpo(caixa.select_one("h5"))
        if not link or not titulo:
            raise ErroColeta("Um cartão do PSG veio sem título ou link.")
        horario = limpo(caixa.select_one(".opportunities__info"))
        cartoes.append({"titulo": titulo, "url": link["href"], "horario": horario})
    return cartoes


def ler_cartoes_pagos(html: str) -> list[dict[str, str]]:
    cartoes = []
    for item in ler(html).select(".listing-item"):
        link = item.select_one('a.content__title[href*="/produto/"]')
        if not link or not limpo(link):
            raise ErroColeta("Um cartão de curso pago veio sem título ou link.")
        cartoes.append({"titulo": limpo(link), "url": link["href"]})
    return cartoes


def ler_detalhes(html: str) -> dict[str, str]:
    """{rótulo em minúsculas: valor}, da barra de dados e das abas."""
    sopa = ler(html)
    pares = [
        *zip(sopa.select(".item-content__label"), sopa.select(".item-content__info")),
        *zip(sopa.select(".tab-header-item"), sopa.select(".tab-content-item")),
    ]
    dados = {limpo(rotulo).rstrip(": ").casefold(): limpo(valor) for rotulo, valor in pares}
    dados["preço"] = limpo(sopa.select_one(".prices-payment"))
    return dados


def nome_curto(titulo: str) -> str:
    """'INFORMÁTICA BÁSICA - SOBRAL - NOITE - 2027.12.4' -> 'Informática Básica (noite)'."""
    partes = [p.strip(" *") for p in re.split(r"\s+[-–—]\s+", titulo)]
    turno = next((p.lower() for p in partes if p.lower() in {"manhã", "tarde", "noite"}), "")
    nome = " - ".join(
        p
        for p in partes
        if p
        and p.casefold() != CIDADE
        and p.lower() != turno
        and not re.fullmatch(r"\d{4}\.\d+\.\d+", p)
        and not re.fullmatch(r"M[ÓO]DULO\s+\w+", p, re.IGNORECASE)
    )
    if nome.isupper():
        palavras = []
        for i, palavra in enumerate(nome.split()):
            if palavra.strip("()") in SIGLAS:
                palavras.append(palavra)
            elif i and palavra.lower() in MINUSCULAS:
                palavras.append(palavra.lower())
            else:
                inicio = 1 if palavra.startswith("(") else 0
                palavras.append(palavra[: inicio + 1] + palavra[inicio + 1 :].lower())
        nome = " ".join(palavras)
    return f"{nome} ({turno})" if turno else nome


def requisitos(texto_idade: str, escolaridade: str) -> str:
    idade = re.search(r"\d+", texto_idade)
    partes = [f"a partir de {idade.group()} anos" if idade else "", escolaridade.strip(" .")]
    return " · ".join(p for p in partes if p)


def montar_psg(cartao: dict[str, str], dados: dict[str, str]) -> dict[str, str]:
    inicio = data_do_texto(dados.get("data início", ""))
    prazo = data_do_texto(dados.get("prazo para inscrição", ""))
    if not inicio or not prazo:
        raise ErroColeta(f"Sem data de início ou prazo de inscrição: {cartao['url']}")
    fim = data_do_texto(dados.get("data final", ""))
    # Às vezes o site põe um intervalo de datas no lugar dos dias da semana.
    dias = dados.get("periodicidade", "")
    if inicio_alternativo := data_do_texto(dias):
        dias = ""
        if inicio_alternativo != inicio:
            print(f"! o site diverge no início: {inicio:%d/%m} ou {inicio_alternativo:%d/%m}: {cartao['url']}")
    return {
        "tipo": "psg",
        "nome": nome_curto(cartao["titulo"]),
        "url": cartao["url"],
        "inicio": inicio.isoformat(),
        "fim": fim.isoformat() if fim else "",
        "limite": prazo.isoformat(),
        "horario": re.sub(r"\s*-\s*", " às ", cartao["horario"]),
        "dias": dias,
        "carga": dados.get("carga horária", ""),
        "requisitos": requisitos(dados.get("idade mínima", ""), dados.get("escolaridade", "")),
        "unidade": dados.get("unidade", ""),
        "preco": "",
    }


def ler_preco(texto: str) -> str:
    """Preço à vista cobrado hoje: o valor de 'Por:', ou o primeiro que aparece."""
    achado = re.search(rf"Por:\s*{VALOR}", texto) or re.search(VALOR, texto)
    return f"R$ {achado.group(1)}" if achado else ""


def montar_pago(cartao: dict[str, str], dados: dict[str, str]) -> dict[str, str]:
    periodo = dados.get("período", "")
    datas = re.findall(r"\d{1,2}/\d{1,2}/\d{2,4}", periodo)
    inicio = data_do_texto(datas[0] if datas else dados.get("data", ""))
    preco = ler_preco(dados["preço"])
    if not inicio or not preco:
        raise ErroColeta(f"Sem data de início ou preço: {cartao['url']}")
    fim = data_do_texto(datas[1]) if len(datas) > 1 else None
    modulo = re.search(r"M[ÓO]DULO\s+(\w+)", cartao["titulo"], re.IGNORECASE)
    dias = re.search(r"[-–—]\s*([A-ZÁ ]+)$", periodo)
    texto = dados.get("requisitos", "")
    partes = re.match(r"Idade mínima:\s*(\d+)\s*anos?\s*(?:,|e)?\s*(.*)", texto)
    return {
        "tipo": "pago",
        "nome": nome_curto(cartao["titulo"]),
        "url": cartao["url"],
        "inicio": inicio.isoformat(),
        "fim": fim.isoformat() if fim else "",
        "limite": inicio.isoformat(),
        "horario": dados.get("horário", ""),
        "dias": dias.group(1).strip().lower() if dias else "",
        "carga": dados.get("carga horária", ""),
        "requisitos": requisitos(*partes.groups()) if partes else texto,
        "unidade": dados.get("unidade", ""),
        "preco": preco + (f" (módulo {modulo.group(1).upper()})" if modulo else ""),
    }


# ---------- coleta ----------


def coletar(aceitar_vazio: bool) -> tuple[list[dict[str, str]], dict[str, str]]:
    unidades = ler_unidades(baixar(URL_PSG))
    codigos = [codigo for nome, codigo in unidades.items() if CIDADE in nome.casefold()]
    psg = []
    if codigos:
        resposta = baixar(
            URL_FILTRO, {"action": "_theme_filter_units", "units": ",".join(codigos)}
        )
        psg = ler_cartoes_psg(resposta)
    pagos = ler_cartoes_pagos(baixar(URL_PAGOS))
    for nome, cartoes in (("gratuito", psg), ("pago", pagos)):
        if not cartoes and not aceitar_vazio:
            raise ErroColeta(
                f"Nenhum curso {nome} encontrado. Confira no site; se for isso mesmo, "
                "rode com --aceitar-vazio."
            )

    def completar(item):
        montar, cartao = item
        return montar(cartao, ler_detalhes(baixar(cartao["url"])))

    tarefas = [(montar_psg, c) for c in psg] + [(montar_pago, c) for c in pagos]
    with ThreadPoolExecutor(max_workers=3) as executor:
        return list(executor.map(completar, tarefas)), unidades


# ---------- nota ----------


def br(iso: str) -> str:
    return date.fromisoformat(iso).strftime("%d/%m/%Y") if iso else ""


def celula(texto: str) -> str:
    return texto.replace("|", "\\|").replace("$", "\\$")


def carga_br(curso: dict[str, str]) -> str:
    return curso["carga"] + ("h" if curso["carga"].isdigit() else "")


def sem_turno(nome: str) -> str:
    return re.sub(r" \((?:manhã|tarde|noite)\)$", "", nome)


def sugerir(curso: dict[str, str], cursos: list[dict[str, str]], regras: list[dict[str, str]]) -> str:
    """A primeira regra cujo curso está aberto; '' se não houver."""
    for regra in regras:
        if regra["de"] != sem_turno(curso["nome"]):
            continue
        alvos = [c for c in cursos if sem_turno(c["nome"]) == regra["para"]]
        if not alvos:
            continue
        nome = celula(regra["para"])
        if len(alvos) == 1:
            link = f"[{nome}]({alvos[0]['url']})"
        else:  # mais de uma turma: leva à seção, para a pessoa escolher
            secao = SECAO_PAGOS if alvos[0]["tipo"] == "pago" else SECAO_PSG
            link = f"[[#{secao}\\|{nome}]]"
        preco = "" if alvos[0]["preco"] else ", gratuito"
        return f"💡 {regra['frase']} {link}, {celula(carga_curta(alvos[0]))}{preco}"
    return ""


def carga_curta(curso: dict[str, str]) -> str:
    """'1200h | 3 módulos' -> '1200h'."""
    return carga_br(curso).split("|")[0].strip()


def dias_curtos(texto: str) -> str:
    """'seg ter qua' ou 'Segunda a quarta' -> 'seg a qua'; outros textos ficam como estão."""
    semana = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
    dias = [p[:3].replace("sab", "sáb") for p in texto.lower().split() if p != "a"]
    if not dias or any(d not in semana for d in dias):
        return texto
    posicoes = [semana.index(d) for d in dias]
    if " a " in f" {texto.lower()} " or (
        len(dias) > 2 and posicoes == list(range(posicoes[0], posicoes[0] + len(dias)))
    ):
        return f"{dias[0]} a {dias[-1]}"
    return " e ".join(p for p in (", ".join(dias[:-1]), dias[-1]) if p)


def periodo(curso: dict[str, str]) -> str:
    """'11/01 a 25/03/2027', com o ano do início só quando é diferente."""
    inicio, fim = br(curso["inicio"]), br(curso["fim"])
    if not fim:
        return inicio
    return f"{inicio[:5] if inicio[-4:] == fim[-4:] else inicio} a {fim}"


def linha(curso: dict[str, str], imagens: dict[str, str], sugestao: str) -> str:
    imagem = next((arq for trecho, arq in imagens.items() if trecho in curso["url"]), "")
    horario = " · ".join(p for p in (dias_curtos(curso["dias"]), curso["horario"]) if p)
    local = "" if curso["unidade"] == UNIDADE_PADRAO else f"<br>📍 {celula(curso['unidade'])}"
    final = (
        f"💰 {curso['preco']}"
        if curso["tipo"] == "pago"
        else f"📝 Inscrição até {br(curso['limite'])}"
    )
    selo = f"<br>{SELO}" if curso.get("minha") else ""
    celulas = [
        f"[{celula(curso['nome'])}]({curso['url']}){selo}" + (f" ![[{imagem}]]" if imagem else ""),
        f"📅 {periodo(curso)} · {celula(carga_curta(curso))}",
        f"🕒 {celula(horario)}{local}",
        celula(final),
        sugestao,
    ]
    return "| " + " | ".join(celulas) + " |"


def tabela(
    cursos: list[dict[str, str]],
    ultima: str,
    imagens: dict[str, str],
    todos: list[dict[str, str]],
    regras: list[dict[str, str]],
) -> str:
    if not cursos:
        return "Nenhuma turma com inscrição aberta no momento."
    titulos = ["Curso", "Aulas", "Horário", ultima, "Veja também"]
    ordenados = sorted(cursos, key=lambda c: (c["inicio"], c["nome"]))
    return "\n".join(
        [
            "| " + " | ".join(titulos) + " |",
            "| " + " | ".join("---" for _ in titulos) + " |",
            *(linha(c, imagens, sugerir(c, todos, regras)) for c in ordenados),
        ]
    )


def abertos_do(nome: str, trilha: dict, cursos: list[dict[str, str]]) -> list[dict[str, str]]:
    return [c for c in cursos if trilha["cursos"][nome]["busca"] in c["nome"].casefold()]


def passo(nome: str, trilha: dict, cursos: list[dict[str, str]]) -> str:
    """Nome, detalhes e link. O estilo do site reconhece a turma aberta pelo link em negrito."""
    dados = trilha["cursos"][nome]
    abertos = abertos_do(nome, trilha, cursos)
    detalhes = [dados.get("descricao", ""), dados.get("carga", "")]
    for curso in abertos:
        if curso.get("minha"):
            turno = re.search(r"\((manhã|tarde|noite)\)$", curso["nome"])
            prefixo = f"turma da {turno.group(1)} " if turno and len(abertos) > 1 else ""
            detalhes.append(f"{prefixo}com o professor Jocilé")
    link = ""
    if len(abertos) == 1:
        link = f" **[Inscrição]({abertos[0]['url']})**"
    elif abertos:
        secao = SECAO_PAGOS if abertos[0]["tipo"] == "pago" else SECAO_PSG
        link = f" **[[#{secao}|Ver turmas]]**"
    elif dados.get("nota"):
        link = f" [[{dados['nota']}|Ver material]]"
    else:
        detalhes.append("sem turma agora")
    rotulo = nome + ("\\*" if dados.get("nao_ministrei") else "")
    return f"**{rotulo}**<br>{' · '.join(d for d in detalhes if d)}{link}"


def montar_trilha(trilha: dict, cursos: list[dict[str, str]]) -> str:
    """Um callout `trilha` por caminho; o desenho fica em quartz/styles/custom.scss."""
    if not trilha:
        return ""
    blocos = [f"> [!trilha] 🚩 Comece aqui\n> 1. {passo(trilha['inicio'], trilha, cursos)}"]
    for caminho in trilha["caminhos"]:
        etapas = caminho["etapas"]
        abertas = sum(any(abertos_do(n, trilha, cursos) for n in opcoes) for opcoes in etapas)
        contagem = f"{len(etapas)} etapa{'s' if len(etapas) > 1 else ''}"
        if abertas:
            contagem += f" · {abertas} aberta{'s' if abertas > 1 else ''}"
        linhas = [f"> [!trilha]{'+' if abertas else '-'} {caminho['titulo']} *{contagem}*"]
        for numero, opcoes in enumerate(etapas, start=2):  # a etapa 1 é comum a todos
            if len(opcoes) == 1:
                linhas.append(f"> {numero}. {passo(opcoes[0], trilha, cursos)}")
            else:
                linhas.append(f"> {numero}. Escolha um:")
                linhas += [f">     - {passo(nome, trilha, cursos)}" for nome in opcoes]
        blocos.append("\n".join(linhas))
    return f"""
## {SECAO_TRILHA}

Um mapa para planejar os estudos, com cursos que já ministrei no Senac. A ordem é uma recomendação, não uma exigência.

{(chr(10) * 2).join(blocos)}

\\* Curso que ainda não ministrei.
"""


def montar_nota(
    cursos: list[dict[str, str]],
    imagens: dict[str, str],
    regras: list[dict[str, str]],
    trilha: dict,
    agora: datetime,
) -> str:
    psg = [c for c in cursos if c["tipo"] == "psg"]
    pagos = [c for c in cursos if c["tipo"] == "pago"]
    atalho = f" · [[#{SECAO_TRILHA}|Trilha]]" if trilha else ""
    aviso = (
        f"\n\n{SELO}: turmas comigo. As outras podem ter outro instrutor."
        if any(c.get("minha") for c in cursos)
        else ""
    )
    return f"""---
title: 🏫 Cursos do Senac em Sobral
description: Cursos presenciais gratuitos e pagos do Senac em Sobral, com datas, horários e preços.
aliases:
  - cursos_senac_sobral_psg
tags:
  - senac
  - cursos
  - psg
coletado_em: {agora:%Y-%m-%d %H:%M}
cssclasses:
  - cards
  - cards-cols-3
---

%% Nota gerada por scripts/cursos_senac/atualizar.py. Não edite à mão. %%

Consultado em **{agora:%d/%m/%Y}**. Clique no curso para ver requisitos e vagas na página oficial. As aulas são no {UNIDADE_PADRAO}, salvo quando o card indicar outro local.

[[#{SECAO_PSG}|Gratuitos]] · [[#{SECAO_PAGOS}|Pagos]]{atalho}{aviso}

## {SECAO_PSG}

Bolsas do [Programa Senac de Gratuidade]({URL_PSG}).

{tabela(psg, "Inscrição", imagens, cursos, regras)}

## {SECAO_PAGOS}

Turmas do [catálogo do Senac Sobral]({URL_PAGOS}).

{tabela(pagos, "Preço", imagens, cursos, regras)}
{montar_trilha(trilha, cursos)}"""


def resumo_do_corpo(nota: str) -> str:
    """Hash do corpo, sem o frontmatter (que o Obsidian costuma reformatar)."""
    corpo = re.sub(r"\A---\n.*?\n---\n", "", nota.replace("\r\n", "\n"), flags=re.DOTALL)
    return hashlib.sha256("\n".join(l.rstrip() for l in corpo.strip().splitlines()).encode()).hexdigest()


# ---------- relatório ----------


def comparar(antes: list[dict[str, str]], depois: list[dict[str, str]]) -> list[str]:
    velhos, novos = {c["url"]: c for c in antes}, {c["url"]: c for c in depois}
    saida = [f"+ entrou: {c['nome']}" for url, c in novos.items() if url not in velhos]
    saida += [f"- saiu: {c['nome']}" for url, c in velhos.items() if url not in novos]
    for url in velhos.keys() & novos.keys():
        for campo in ("preco", "inicio", "fim", "limite", "horario", "requisitos", "unidade"):
            a, d = velhos[url].get(campo, ""), novos[url][campo]
            if a != d:
                saida.append(f"~ mudou {campo} de {novos[url]['nome']}: {a} -> {d}")
    return saida


def avisar_sem_sugestao(
    antes: list[dict[str, str]], depois: list[dict[str, str]], regras: list[dict[str, str]]
) -> list[str]:
    """Cursos que apareceram agora e não têm regra em sugestoes.json."""
    conhecidos = {sem_turno(c["nome"]) for c in antes} | {r["de"] for r in regras}
    novos = {sem_turno(c["nome"]) for c in depois} - conhecidos
    return [f"? curso novo sem sugestão: {nome}" for nome in sorted(novos)]


def slug(url: str) -> str:
    return url.rstrip("/").rsplit("/", 1)[-1]


def avisar_instrutor(cursos: list[dict[str, str]], trilha: dict, minhas: dict[str, bool]) -> list[str]:
    """Turmas de cursos que o professor ministra e que ainda não foram marcadas."""
    buscas = [d["busca"] for d in trilha.get("cursos", {}).values() if not d.get("nao_ministrei")]
    return [
        f"? a turma é sua? {c['nome']}: {slug(c['url'])}"
        for c in cursos
        if slug(c["url"]) not in minhas and any(b in c["nome"].casefold() for b in buscas)
    ]


def avisar_unidades(conhecidas: list[str], unidades: dict[str, str]) -> list[str]:
    avisos = []
    for nome in sorted(set(unidades) - set(conhecidas)):
        situacao = "incluída" if CIDADE in nome.casefold() else "fica em Sobral? Não foi incluída"
        avisos.append(f"! unidade nova no PSG: {nome} ({situacao})")
    return avisos


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--simular", action="store_true", help="mostra o resultado sem gravar")
    parser.add_argument("--aceitar-vazio", action="store_true", help="aceita uma lista sem cursos")
    parser.add_argument("--sobrescrever", action="store_true", help="descarta edições manuais na nota")
    args = parser.parse_args()

    estado = json.loads(ESTADO.read_text("utf-8")) if ESTADO.exists() else {}
    imagens = json.loads(IMAGENS.read_text("utf-8")) if IMAGENS.exists() else {}
    regras = json.loads(SUGESTOES.read_text("utf-8")) if SUGESTOES.exists() else []
    trilha = json.loads(TRILHA.read_text("utf-8")) if TRILHA.exists() else {}
    minhas = json.loads(MINHAS.read_text("utf-8")) if MINHAS.exists() else {}
    if (
        estado
        and NOTA.exists()
        and resumo_do_corpo(NOTA.read_text("utf-8")) != estado["corpo"]
        and not (args.simular or args.sobrescrever)
    ):
        print("ERRO: a nota foi editada à mão desde a última coleta. Nada foi gravado.")
        print("Veja com git diff; para descartar as edições, use --sobrescrever.")
        return 1

    try:
        todos, unidades = coletar(args.aceitar_vazio)
    except ErroColeta as erro:
        print(f"ERRO: {erro}\nA nota não foi alterada.")
        return 1

    agora = datetime.now()
    hoje = agora.date().isoformat()
    cursos = [c for c in todos if c["limite"] >= hoje]
    for curso in todos:
        if curso["limite"] < hoje:
            print(f"x fora da nota, prazo encerrado em {br(curso['limite'])}: {curso['nome']}")
    for curso in cursos:
        curso["minha"] = minhas.get(slug(curso["url"]), False)
    for aviso in avisar_instrutor(cursos, trilha, minhas):
        print(aviso)
    if estado:
        avisos = avisar_unidades(estado["unidades"], unidades)
        avisos += comparar(estado["cursos"], cursos)
        avisos += avisar_sem_sugestao(estado["cursos"], cursos, regras)
        print(*avisos, sep="\n", end="\n" if avisos else "")

    nota = montar_nota(cursos, imagens, regras, trilha, agora)
    gratuitos = sum(c["tipo"] == "psg" for c in cursos)
    print(f"{gratuitos} gratuitos e {len(cursos) - gratuitos} pagos.")
    if args.simular:
        print("\n" + nota)
        return 0

    NOTA.write_text(nota, "utf-8", newline="\n")
    novo = {"corpo": resumo_do_corpo(nota), "unidades": sorted(unidades), "cursos": cursos}
    ESTADO.write_text(json.dumps(novo, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
    print(f"Nota gravada: {NOTA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
