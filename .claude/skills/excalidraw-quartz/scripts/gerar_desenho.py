"""Gera um desenho do Excalidraw (.excalidraw.md) a partir de uma lista Markdown.

Uso:
    python gerar_desenho.py arvore    topico.md "content/notas/X/Mapa de X.excalidraw.md"
    python gerar_desenho.py conceitos topico.md "content/notas/X/Mapa de X.excalidraw.md"
    python gerar_desenho.py bussola   topico.md "content/notas/X/Bussola de X.excalidraw.md"
    python gerar_desenho.py quadros   topico.md "content/notas/X/Como funciona X.excalidraw.md"

O tópico é uma lista aninhada com um único item na raiz. O script calcula todas as
posições e nunca troca um desenho que já existe, a não ser com --sobrescrever.
Só usa a biblioteca padrão.
"""

import argparse
import hashlib
import json
import math
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

# Largura fixa: a escala no celular depende só dela. Com 480 (+ 40 de margem do plugin),
# a fonte 18 aparece com uns 11 px numa tela de 375 px.
LARGURA = 480
# A bússola precisa de três colunas. No celular ela encolhe, e o leitor usa o zoom.
LARGURA_BUSSOLA = 740
ALTURA_LINHA = 1.25
NIVEIS_ARVORE = 5
MUITOS_ITENS = 25

PRETO = "#1e1e1e"
CINZA = "#e9ecef"
# (contorno, fundo, fundo claro): cores da paleta do Excalidraw, que o plugin do site
# sabe converter para o modo escuro. Cor de fora da paleta não troca de tema.
CORES = [
    ("#1971c2", "#a5d8ff", "#e7f5ff"),
    ("#2f9e44", "#b2f2bb", "#ebfbee"),
    ("#f08c00", "#ffec99", "#fff9db"),
    ("#e03131", "#ffc9c9", "#fff5f5"),
    ("#6741d9", "#d0bfff", "#f3f0ff"),
    ("#0c8599", "#99e9f2", "#e3fafc"),
]

# Largura das letras em centésimos do tamanho da fonte. É a maior entre Virgil (Obsidian),
# Segoe UI e Arial, porque o site pode mostrar outra fonte no lugar da Virgil.
LARGURAS = {
    letra: largura
    for largura, letras in {
        30: "!',.:;il|",
        35: "jí·",
        40: '"',
        45: "()-rº°ª•’`",
        50: " /\\[]cçfky“",
        55: "*Isv”Í",
        60: "17?bdeghnopqtuxz{}Làáóôõúü",
        65: "4569FJé",
        70: "03a+<=>^–×âãêAEKPSVXYÀÂÃÉÊ",
        75: "2BCHNRUwÚÜ",
        80: "#$&8DGOQTZÁÓÔÕ",
        85: "_~Ç",
        90: "Mm",
        95: "W%",
        105: "@",
    }.items()
    for letra in letras
}


class ErroTopico(ValueError):
    """O tópico não dá para desenhar; a mensagem diz o que corrigir."""


@dataclass
class No:
    titulo: str
    complemento: str = ""
    filhos: list["No"] = field(default_factory=list)

    @property
    def texto(self) -> str:
        return f"{self.titulo} {self.complemento}".strip()


# ---------- leitura do tópico ----------


def limpar(texto: str) -> str:
    """Tira a marcação que o Excalidraw mostraria como texto cru."""
    texto = re.sub(r"!?\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", texto)
    texto = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", texto)
    texto = texto.replace("**", "").replace("`", "")
    return " ".join(texto.split())


def criar_no(texto: str, linha: int) -> No:
    if "%%" in texto or "# Drawing" in texto:
        raise ErroTopico(f"Linha {linha}: '%%' e '# Drawing' quebram o formato do arquivo; mude o texto.")
    negrito = re.match(r"\*\*(.+?)\*\*[\s:]*(.*)", texto)
    titulo, complemento = negrito.groups() if negrito else (texto, "")
    no = No(limpar(titulo), limpar(complemento))
    if not no.titulo:
        raise ErroTopico(f"Linha {linha}: item vazio.")
    return no


def ler_topico(texto: str) -> No:
    raiz = None
    pilha: list[tuple[int, No]] = []
    for n, linha in enumerate(unicodedata.normalize("NFC", texto).lstrip("\ufeff").splitlines(), 1):
        if not linha.strip():
            continue
        item = re.match(r"(\s*)(?:[-*+]|\d+[.)])(?:\s+(.*))?$", linha)
        if not item:
            raise ErroTopico(f"Linha {n}: só entram itens de lista ('- texto').")
        recuo = len(item[1].expandtabs(4))
        no = criar_no((item[2] or "").strip(), n)
        fechado = None
        while pilha and pilha[-1][0] >= recuo:
            fechado = pilha.pop()[0]
        if fechado is not None and fechado != recuo:
            raise ErroTopico(f"Linha {n}: o recuo não bate com nenhum item acima.")
        if pilha:
            pilha[-1][1].filhos.append(no)
        elif raiz is None:
            raiz = no
        else:
            raise ErroTopico(f"Linha {n}: há mais de um item na raiz. Crie um item que junte todos.")
        pilha.append((recuo, no))
    if raiz is None:
        raise ErroTopico("O tópico está vazio.")
    if not raiz.filhos:
        raise ErroTopico("A raiz não tem subitens; não há o que desenhar.")
    return raiz


# ---------- medida do texto ----------


def largura_texto(texto: str, tamanho: float) -> float:
    total = 0
    for letra in texto:
        if letra == "\ufe0f" or unicodedata.combining(letra):
            continue
        # fora da tabela: emoji e setas são largos; o resto fica perto de uma maiúscula
        total += LARGURAS.get(letra, 140 if ord(letra) >= 0x2000 else 90)
    return total * tamanho / 100


def quebrar(texto: str, largura: float, tamanho: float) -> list[str]:
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = f"{atual} {palavra}".strip()
        if largura_texto(teste, tamanho) <= largura:
            atual = teste
            continue
        if atual:
            linhas.append(atual)
        atual = ""
        for letra in palavra:  # só parte a palavra que não cabe sozinha
            if atual and largura_texto(atual + letra, tamanho) > largura:
                linhas.append(atual)
                atual = ""
            atual += letra
    return linhas + [atual] if atual else linhas


def altura_texto(linhas: list[str], tamanho: float) -> float:
    return len(linhas) * tamanho * ALTURA_LINHA


# ---------- elementos do Excalidraw ----------


class Tela:
    """Junta os elementos. As setas ficam atrás das caixas."""

    def __init__(self):
        self.setas: list[dict] = []
        self.resto: list[dict] = []

    @property
    def elementos(self) -> list[dict]:
        return self.setas + self.resto

    def _base(self, chave: str, tipo: str, x, y, largura, altura, grupo="", **extra) -> dict:
        resumo = hashlib.sha1(chave.encode()).hexdigest()
        return {
            "id": resumo[:8],
            "type": tipo,
            "x": round(x, 2),
            "y": round(y, 2),
            "width": round(largura, 2),
            "height": round(altura, 2),
            "angle": 0,
            "strokeColor": PRETO,
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [hashlib.sha1(f"grupo {grupo}".encode()).hexdigest()[:8]] if grupo else [],
            "frameId": None,
            "roundness": None,
            "seed": int(resumo[8:15], 16) + 1,
            "version": 1,
            "versionNonce": int(resumo[15:22], 16) + 1,
            "isDeleted": False,
            "boundElements": [],
            "updated": 1,
            "link": None,
            "locked": False,
            **extra,
        }

    def forma(self, chave, tipo, x, y, largura, altura, contorno, fundo, grupo="") -> dict:
        el = self._base(chave, tipo, x, y, largura, altura, grupo)
        el["strokeColor"], el["backgroundColor"] = contorno, fundo
        el["roundness"] = {"type": 3 if tipo == "rectangle" else 2}
        self.resto.append(el)
        return el

    def texto(self, chave, x, y, largura, linhas, tamanho, alinhar="left", grupo="", dono=None, original=None):
        texto = "\n".join(linhas)
        el = self._base(
            chave,
            "text",
            x,
            y,
            largura,
            altura_texto(linhas, tamanho),
            grupo,
            text=texto,
            rawText=original or texto,
            originalText=original or texto,
            fontSize=tamanho,
            fontFamily=1,
            textAlign=alinhar,
            verticalAlign="middle" if dono else "top",
            containerId=dono["id"] if dono else None,
            autoResize=True,
            lineHeight=ALTURA_LINHA,
        )
        if dono:
            dono["boundElements"].append({"id": el["id"], "type": "text"})
        self.resto.append(el)

    def seta(self, chave, inicio, fim, cor, de=None, para=None, ponta=True):
        """Linha reta de 2 pontos: com 3 ou mais, o site desenha uma curva."""
        dx, dy = fim[0] - inicio[0], fim[1] - inicio[1]
        el = self._base(
            chave,
            "arrow",
            *inicio,
            abs(dx),
            abs(dy),
            points=[[0, 0], [round(dx, 2), round(dy, 2)]],
            lastCommittedPoint=None,
            startBinding=self._prender(de, inicio),
            endBinding=self._prender(para, fim),
            startArrowhead=None,
            endArrowhead="arrow" if ponta else None,
            elbowed=False,
        )
        el["strokeColor"] = cor
        for forma in (de, para):
            if forma:
                forma["boundElements"].append({"id": el["id"], "type": "arrow"})
        self.setas.append(el)

    @staticmethod
    def _prender(forma, ponto):
        if not forma:
            return None
        fixo = [
            round(min(max((ponto[0] - forma["x"]) / forma["width"], 0), 1), 4),
            round(min(max((ponto[1] - forma["y"]) / forma["height"], 0), 1), 4),
        ]
        return {"elementId": forma["id"], "focus": 0, "gap": 4, "fixedPoint": fixo, "mode": "orbit"}


# ---------- mapa em árvore ----------


def profundidade(no: No) -> int:
    return 1 + max(map(profundidade, no.filhos), default=0)


def contar(no: No) -> int:
    return 1 + sum(map(contar, no.filhos))


def desenhar_arvore(raiz: No) -> list[dict]:
    """Um item por linha, com recuo por nível, como uma árvore de pastas."""
    if profundidade(raiz) > NIVEIS_ARVORE:
        raise ErroTopico(f"A árvore aceita até {NIVEIS_ARVORE} níveis; divida em mais de um desenho.")
    tela = Tela()
    recuo, tronco, espaco, margem = 48, 18, 14, 12

    def caixa(no, caminho, x, y, nivel, cor):
        tamanho = 24 if nivel == 0 else 20 if nivel == 1 else 18
        maximo = LARGURA - x - 2 * margem
        linhas = quebrar(no.texto, maximo, tamanho)
        # a raiz ocupa a largura toda, para a escala do desenho ser sempre a mesma
        largura = maximo if nivel == 0 else max(largura_texto(l, tamanho) for l in linhas)
        altura = altura_texto(linhas, tamanho) + 2 * (margem if nivel < 2 else 8)
        contorno, fundo, claro = cor or (PRETO, CINZA, CINZA)
        fundo = fundo if nivel < 2 else claro
        el = tela.forma(f"caixa {caminho}", "rectangle", x, y, largura + 2 * margem, altura, contorno, fundo)
        topo_texto = y + (altura - altura_texto(linhas, tamanho)) / 2
        chave = f"texto {caminho}"
        tela.texto(chave, x + margem, topo_texto, largura, linhas, tamanho, "center", dono=el, original=no.texto)

        base = y + altura
        eixo, meio = x + tronco, None
        for i, filho in enumerate(no.filhos):
            cor_filho = cor or CORES[i % len(CORES)]
            nome = f"{caminho}.{i}"
            topo = base + espaco + (6 if nivel == 0 and i else 0)
            el_filho, base = caixa(filho, nome, x + recuo, topo, nivel + 1, cor_filho)
            meio = topo + el_filho["height"] / 2
            tela.seta(f"galho {nome}", (eixo, meio), (x + recuo - 3, meio), cor_filho[0], para=el_filho)
        if meio is not None:
            tela.seta(f"tronco {caminho}", (eixo, y + altura), (eixo, meio), contorno, de=el, ponta=False)
        return el, base

    caixa(raiz, "0", 0, 0, 0, None)
    return tela.elementos


# ---------- blocos com título e linhas ----------


@dataclass
class Bloco:
    titulo: list[str]
    corpo: list[str]
    altura: float


def itens_do(no: No) -> list[str]:
    return ([no.complemento] if no.complemento else []) + [f.texto for f in no.filhos]


def preparar_bloco(titulo: str, itens: list[str], largura: float, margem=12) -> Bloco:
    util = largura - 2 * margem
    linhas = quebrar(titulo, util, 22)
    marca = "• " if len(itens) > 1 else ""
    corpo = [linha for item in itens for linha in quebrar(marca + item, util, 18)]
    altura = altura_texto(linhas, 22) + (6 + altura_texto(corpo, 18) if corpo else 0) + 2 * margem
    return Bloco(linhas, corpo, altura)


def desenhar_bloco(tela: Tela, nome: str, bloco: Bloco, x, y, largura, altura, cor, margem=12, recuo_topo=0) -> dict:
    util = largura - 2 * margem
    forma = tela.forma(nome, "rectangle", x, y, largura, altura, cor[0], cor[1], nome)
    topo = y + margem + recuo_topo
    tela.texto(f"{nome} titulo", x + margem, topo, util, bloco.titulo, 22, grupo=nome)
    if bloco.corpo:
        topo += altura_texto(bloco.titulo, 22) + 6
        tela.texto(f"{nome} corpo", x + margem, topo, util, bloco.corpo, 18, grupo=nome)
    return forma


# ---------- mapa de conceitos ----------


def desenhar_conceitos(raiz: No) -> list[dict]:
    """Centro com blocos em volta: 2 em cima e 2 embaixo; o 5º vai no pé e o 6º no topo."""
    blocos = raiz.filhos
    if not 4 <= len(blocos) <= 6:
        raise ErroTopico(f"O mapa de conceitos pede de 4 a 6 blocos; há {len(blocos)}. Use 'arvore' ou ajuste.")
    if profundidade(raiz) > 3:
        raise ErroTopico("O mapa de conceitos tem 3 níveis: centro, blocos e linhas dos blocos.")

    tela = Tela()
    vao = 30
    larg = (LARGURA - vao) / 2
    prontos = [preparar_bloco(b.titulo, itens_do(b), larg) for b in blocos]
    # linhas do desenho, de cima para baixo; None é o centro
    linhas = [[0, 1], None, [2, 3]]
    if len(blocos) >= 5:
        linhas.append([4])
    if len(blocos) == 6:
        linhas.insert(0, [5])

    larg_texto = 180
    t_centro = quebrar(raiz.titulo, larg_texto, 24)
    c_centro = quebrar(raiz.complemento, larg_texto, 18)
    alt_texto = altura_texto(t_centro, 24) + altura_texto(c_centro, 18)
    # o retângulo do texto cabe na elipse quando cada lado é multiplicado por raiz de 2
    larg_c, alt_c = larg_texto * math.sqrt(2) + 6, alt_texto * math.sqrt(2) + 16

    y, formas, centro = 0, {}, None
    for linha in linhas:
        if linha is None:
            y += 24  # respiro para as setas diagonais
            x = (LARGURA - larg_c) / 2
            centro = tela.forma("centro", "ellipse", x, y, larg_c, alt_c, PRETO, CINZA, "centro")
            tx, ty = (LARGURA - larg_texto) / 2, y + (alt_c - alt_texto) / 2
            tela.texto("centro titulo", tx, ty, larg_texto, t_centro, 24, "center", "centro")
            if c_centro:
                ty += altura_texto(t_centro, 24)
                tela.texto("centro texto", tx, ty, larg_texto, c_centro, 18, "center", "centro")
            y += alt_c + 24 + vao
            continue
        altura = max(prontos[i].altura for i in linha)
        for coluna, i in enumerate(linha):
            x = coluna * (larg + vao) if len(linha) == 2 else (LARGURA - larg) / 2
            formas[i] = desenhar_bloco(tela, f"bloco {i}", prontos[i], x, y, larg, altura, CORES[i])
        y += altura + vao

    cx, cy = centro["x"] + centro["width"] / 2, centro["y"] + centro["height"] / 2
    for i, forma in sorted(formas.items()):
        acima = forma["y"] < centro["y"]
        lado = 0 if i >= 4 else (-1 if i % 2 == 0 else 1)
        # par: chega no meio do bloco; sozinho: vai reto pelo vão entre as colunas
        alvo_y = forma["y"] + forma["height"] + 4 if acima else forma["y"] - 4
        alvo = (cx + lado * (larg + vao) / 2, alvo_y)
        dx, dy = alvo[0] - cx, alvo[1] - cy
        fator = 1 / math.hypot(dx / (centro["width"] / 2 + 4), dy / (centro["height"] / 2 + 4))
        inicio = (cx + dx * fator, cy + dy * fator)
        tela.seta(f"seta {i}", inicio, alvo, CORES[i][0], de=centro, para=forma)
    return tela.elementos


# ---------- bússola de ideias ----------

# lado: (pergunta, cor). A posição tem sentido fixo, por isso o tópico cita o lado pelo nome.
LADOS = {
    "norte": ("De onde vem?", CORES[0]),
    "oeste": ("O que apoia?", CORES[1]),
    "leste": ("O que contesta ou falta?", CORES[3]),
    "sul": ("Aonde leva?", CORES[2]),
}
VAZIO_BUSSOLA = 125  # altura mínima do bloco, para o aluno escrever no lado em branco


def desenhar_bussola(raiz: No) -> list[dict]:
    """A ideia no centro e as quatro perguntas em cruz. Lado sem itens sai em branco."""
    lados = {no.titulo.lower(): no for no in raiz.filhos}
    if len(raiz.filhos) != 4 or set(lados) != set(LADOS):
        raise ErroTopico("A bússola pede quatro itens, um para cada lado: Norte, Sul, Oeste e Leste.")
    if profundidade(raiz) > 3:
        raise ErroTopico("A bússola tem 3 níveis: a ideia, os lados e as linhas de cada lado.")

    tela = Tela()
    larg, vao, margem = 222, 32, 12
    larg_c = LARGURA_BUSSOLA - 2 * (larg + vao)
    # norte e sul têm espaço livre dos lados, então podem ser mais largos
    larg_v = larg_c + 2 * vao
    larguras = {"norte": larg_v, "sul": larg_v, "oeste": larg, "leste": larg}
    prontos = {lado: preparar_bloco(LADOS[lado][0], itens_do(no), larguras[lado]) for lado, no in lados.items()}
    alturas = {lado: b.altura if b.corpo else max(b.altura, VAZIO_BUSSOLA) for lado, b in prontos.items()}

    ideia = quebrar(raiz.texto, larg_c - 2 * margem, 24)
    alt_c = altura_texto(ideia, 24) + 2 * margem + 8
    lateral = max(alturas["oeste"], alturas["leste"])
    meio = max(lateral, alt_c)
    # o centro não chega perto do norte e do sul quando os lados são altos
    y_meio = alturas["norte"] + vao
    y_centro = y_meio + (meio - alt_c) / 2
    x_centro, x_v = larg + vao, (LARGURA_BUSSOLA - larg_v) / 2

    centro = tela.forma("centro", "rectangle", x_centro, y_centro, larg_c, alt_c, PRETO, CINZA)
    centro["strokeWidth"] = 4
    topo = y_centro + (alt_c - altura_texto(ideia, 24)) / 2
    tela.texto("centro texto", x_centro + margem, topo, larg_c - 2 * margem, ideia, 24, "center", dono=centro, original=raiz.texto)

    posicoes = {
        "norte": (x_v, 0),
        "oeste": (0, y_meio + (meio - lateral) / 2),
        "leste": (LARGURA_BUSSOLA - larg, y_meio + (meio - lateral) / 2),
        "sul": (x_v, y_meio + meio + vao),
    }
    formas = {}
    for lado, (x, y) in posicoes.items():
        altura = alturas[lado] if lado in ("norte", "sul") else lateral
        formas[lado] = desenhar_bloco(tela, lado, prontos[lado], x, y, larguras[lado], altura, LADOS[lado][1])

    cx, cy, folga = LARGURA_BUSSOLA / 2, y_centro + alt_c / 2, 4
    setas = {
        "norte": ((cx, alturas["norte"] + folga), (cx, y_centro - folga)),
        "oeste": ((larg + folga, cy), (x_centro - folga, cy)),
        "leste": ((LARGURA_BUSSOLA - larg - folga, cy), (x_centro + larg_c + folga, cy)),
        "sul": ((cx, y_centro + alt_c + folga), (cx, posicoes["sul"][1] - folga)),
    }
    for lado, (inicio, fim) in setas.items():
        de, para = (centro, formas[lado]) if lado == "sul" else (formas[lado], centro)
        tela.seta(f"seta {lado}", inicio, fim, LADOS[lado][1][0], de=de, para=para)
    return tela.elementos


# ---------- quadros em sequência ----------

QUADROS = (3, 8)
ANTES = "(antes)"  # no fim do título: etapa que acontece uma vez só, antes da sequência


def separar_emoji(titulo: str) -> tuple[str, str]:
    primeiro, _, resto = titulo.partition(" ")
    if resto and not any(letra.isalnum() for letra in primeiro):
        return primeiro, resto.strip()
    return "", titulo


def desenhar_quadros(raiz: No) -> list[dict]:
    """Quadros numerados em duas colunas, lidos como uma história em quadrinhos."""
    quadros = raiz.filhos
    if not QUADROS[0] <= len(quadros) <= QUADROS[1]:
        raise ErroTopico(f"A sequência pede de {QUADROS[0]} a {QUADROS[1]} quadros; há {len(quadros)}.")
    if profundidade(raiz) > 3:
        raise ErroTopico("A sequência tem 3 níveis: título, quadros e a frase de cada quadro.")

    tela = Tela()
    margem, vao_x, vao_y, tam_emoji = 12, 36, 44, 44
    larg = (LARGURA - vao_x) / 2

    titulo = quebrar(raiz.texto, LARGURA - 2 * margem, 24)
    alt_titulo = altura_texto(titulo, 24) + 2 * margem
    topo = tela.forma("titulo", "rectangle", 0, 0, LARGURA, alt_titulo, PRETO, CINZA)
    tela.texto(
        "titulo texto", margem, margem, LARGURA - 2 * margem, titulo, 24, "center", dono=topo, original=raiz.texto
    )

    separados = [separar_emoji(q.titulo) for q in quadros]
    # se um quadro tem emoji, todos reservam o espaço, para os títulos ficarem alinhados
    alt_emoji = tam_emoji * ALTURA_LINHA + 4 if any(emoji for emoji, _ in separados) else 0
    prontos = [
        preparar_bloco(f"{i}. {nome}", itens_do(q), larg) for i, (q, (_, nome)) in enumerate(zip(quadros, separados), 1)
    ]

    formas, y = [], alt_titulo + 24
    for inicio in range(0, len(quadros), 2):
        linha = range(inicio, min(inicio + 2, len(quadros)))
        altura = max(prontos[i].altura for i in linha) + alt_emoji
        for i in linha:
            x, nome, emoji = (i - inicio) * (larg + vao_x), f"quadro {i}", separados[i][0]
            antes = separados[i][1].lower().endswith(ANTES)
            cor = (PRETO, CINZA) if antes else (CORES[0][0], CORES[0][2])
            forma = desenhar_bloco(tela, nome, prontos[i], x, y, larg, altura, cor, recuo_topo=alt_emoji)
            if antes:
                forma["strokeStyle"] = "dashed"
            if emoji:
                tela.texto(f"{nome} emoji", x + margem, y + margem, larg - 2 * margem, [emoji], tam_emoji, grupo=nome)
            formas.append(forma)
        y += altura + vao_y

    for i, (de, para) in enumerate(zip(formas, formas[1:])):
        if i % 2 == 0:  # mesma linha: atravessa o vão entre as colunas
            meio = de["y"] + de["height"] / 2
            pontos = (de["x"] + larg + 4, meio), (para["x"] - 4, meio)
        else:  # próxima linha: desce em diagonal pelo vão entre as linhas
            pontos = (de["x"] + larg / 2, de["y"] + de["height"] + 4), (para["x"] + larg / 2, para["y"] - 4)
        tela.seta(f"seta {i}", *pontos, CORES[0][0], de=de, para=para)
    return tela.elementos


TIPOS = {
    "arvore": desenhar_arvore,
    "conceitos": desenhar_conceitos,
    "bussola": desenhar_bussola,
    "quadros": desenhar_quadros,
}


def montar_desenho(raiz: No, tipo: str) -> list[dict]:
    return TIPOS[tipo](raiz)


# ---------- arquivo ----------


def montar_md(elementos: list[dict]) -> str:
    doc = {
        "type": "excalidraw",
        "version": 2,
        "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
        "elements": elementos,
        "appState": {"theme": "light", "viewBackgroundColor": "#ffffff", "gridSize": None},
        "files": {},
    }
    textos = "".join(f"{e['rawText']} ^{e['id']}\n\n" for e in elementos if e["type"] == "text")
    return (
        "---\n\nexcalidraw-plugin: parsed\ntags: [excalidraw]\n\n---\n"
        "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==\n\n"
        f"# Excalidraw Data\n\n## Text Elements\n{textos}%%\n## Drawing\n```json\n"
        f"{json.dumps(doc, ensure_ascii=False, indent=chr(9))}\n```\n%%"
    )


def validar_saida(saida: Path, sobrescrever: bool) -> None:
    if not saida.name.endswith(".excalidraw.md"):
        raise ErroTopico("O arquivo de saída precisa terminar em .excalidraw.md")
    if re.search(r"[#^\[\]|]", saida.name):
        raise ErroTopico("O nome não pode ter # ^ [ ] |, porque o ![[embed]] deixa de funcionar.")
    if not saida.parent.is_dir():
        raise ErroTopico(f"A pasta não existe: {saida.parent}")
    if saida.exists() and not sobrescrever:
        raise ErroTopico(
            f"O desenho já existe: {saida}\nEle pode ter ajustes feitos à mão. "
            "Use outro nome ou, se o usuário autorizar a troca, --sobrescrever."
        )


def main(argumentos=None) -> int:
    parser = argparse.ArgumentParser(description="Gera .excalidraw.md a partir de uma lista Markdown.")
    parser.add_argument("tipo", choices=TIPOS)
    parser.add_argument("topico", type=Path, help="arquivo com a lista Markdown")
    parser.add_argument("saida", type=Path, help="Nome do desenho.excalidraw.md")
    parser.add_argument("--sobrescrever", action="store_true", help="troca um desenho que já existe")
    args = parser.parse_args(argumentos)
    try:
        validar_saida(args.saida, args.sobrescrever)
        raiz = ler_topico(args.topico.read_text(encoding="utf-8"))
        md = montar_md(montar_desenho(raiz, args.tipo))
        # "x" falha se o arquivo surgiu entre a checagem e a escrita
        with open(args.saida, "w" if args.sobrescrever else "x", encoding="utf-8", newline="\n") as arquivo:
            arquivo.write(md)
    except (ErroTopico, OSError, UnicodeDecodeError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1
    if contar(raiz) > MUITOS_ITENS:
        print(f"Aviso: {contar(raiz)} itens; o desenho fica alto. Considere dividir.", file=sys.stderr)
    opcao = "" if args.tipo == "bussola" else "|static"  # a bússola é larga e precisa do zoom
    print(f"Gerado: {args.saida}\nNa nota: ![[{args.saida.name.removesuffix('.md')}{opcao}]]")
    return 0


if __name__ == "__main__":
    for fluxo in (sys.stdout, sys.stderr):
        fluxo.reconfigure(encoding="utf-8")
    sys.exit(main())
