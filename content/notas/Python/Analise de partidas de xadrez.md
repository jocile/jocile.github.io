---
title: "Análise de partidas de xadrez com Python"
date: 2026-12-28
draft: false
tags:
  - python/pandas
  - python/api
description: "Como baixar partidas do Chess.com com Python, conferir o material lance a lance e descobrir com pandas o que mais pesa no resultado."
Parent: "[[Analise de dados com pandas]]"
Friend: "[[Caminhos com pathlib]]"
---

> [!abstract] Resumo
> Analisei **1.629 partidas rápidas** que joguei em 2025 e 2026 para saber o que decide o resultado. Com dois scripts curtos, você faz o mesmo com as suas.

Para ganhar mais, vale estudar **abertura** ou cuidar melhor das **peças**? Os dados deram uma pista.

## O que os dados mostraram

Cada vitória vale 100%, o empate vale 50% e a derrota, 0%. **Abrir vantagem** é ficar com pelo menos 3 pontos de material a mais, o valor de um cavalo, durante dois lances de cada jogador.

```mermaid
xychart-beta
    title "Média de pontos conforme quem abre vantagem primeiro (%)"
    x-axis ["Eu, brancas", "Eu, pretas", "Ninguém, brancas", "Ninguém, pretas", "Rival, brancas", "Rival, pretas"]
    y-axis 0 --> 100
    bar [88, 83, 55, 41, 23, 13]
```

| Quem abre vantagem | De brancas | De pretas |
| --- | --- | --- |
| **Eu** | 88% em 244 partidas | 83% em 206 |
| **Ninguém** | 55% em 364 | 41% em 356 |
| **O adversário** | 23% em 207 | 13% em 252 |

De pretas, o adversário sai na frente em **31%** das partidas. Já entre as aberturas que mais uso, nenhuma diferença passou do que o acaso explica. A pista: procurar peças sem defesa parece render mais do que trocar de abertura.

## Como fazer

```mermaid
timeline TD
    Baixar : API pública do Chess.com : um arquivo JSON por mês
    Filtrar : só partidas rápidas : regras normais
    Conferir : soma o material : a cada lance
    Agrupar : pandas : média por cor e vantagem
```

Crie um [[Ambientes virtuais com venv|ambiente virtual]] e instale as bibliotecas:

```powershell
pip install requests chess pandas
```

> [!example]- Script 1: `baixar.py`
> Troque `seu-usuario` pelo seu nome no Chess.com.
>
> ```python
> from pathlib import Path
>
> import requests
>
> USUARIO = "seu-usuario"
> PASTA = Path("dados")
> PASTA.mkdir(exist_ok=True)
> CABECALHO = {"User-Agent": "estudo-de-xadrez/1.0"}
>
> url = f"https://api.chess.com/pub/player/{USUARIO}/games/archives"
> resposta = requests.get(url, headers=CABECALHO, timeout=60)
> resposta.raise_for_status()
>
> for mes in resposta.json()["archives"]:
>     ano, numero = mes.split("/")[-2:]
>     if ano >= "2025":
>         dados = requests.get(mes, headers=CABECALHO, timeout=60)
>         dados.raise_for_status()
>         (PASTA / f"{ano}-{numero}.json").write_text(dados.text, encoding="utf-8")
>         print("Baixado:", ano, numero)
> ```

> [!example]- Script 2: `partidas.py`
> Use o mesmo usuário do primeiro script.
>
> ```python
> import io
> import json
> from pathlib import Path
>
> import chess
> import chess.pgn
> import pandas as pd
>
> USUARIO = "seu-usuario"
> VALOR = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3, chess.ROOK: 5, chess.QUEEN: 9}
> EMPATES = {"agreed", "repetition", "stalemate", "insufficient", "50move", "timevsinsufficient"}
>
>
> def saldo(tabuleiro):
>     """Material das brancas menos o das pretas."""
>     return sum(
>         valor * (len(tabuleiro.pieces(peca, chess.WHITE)) - len(tabuleiro.pieces(peca, chess.BLACK)))
>         for peca, valor in VALOR.items()
>     )
>
>
> def quem_abriu_vantagem(pgn):
>     """Primeiro lado com 3 pontos a mais durante dois lances de cada jogador."""
>     partida = chess.pgn.read_game(io.StringIO(pgn))
>     tabuleiro = partida.board()
>     seguidos = {"brancas": 0, "pretas": 0}
>     for lance in partida.mainline_moves():
>         tabuleiro.push(lance)
>         s = saldo(tabuleiro)
>         seguidos["brancas"] = seguidos["brancas"] + 1 if s >= 3 else 0
>         seguidos["pretas"] = seguidos["pretas"] + 1 if s <= -3 else 0
>         for lado, vezes in seguidos.items():
>             if vezes == 4:
>                 return lado
>     return "ninguém"
>
>
> linhas = []
> for arquivo in sorted(Path("dados").glob("*.json")):
>     for p in json.loads(arquivo.read_text(encoding="utf-8"))["games"]:
>         if p["time_class"] != "rapid" or p["rules"] != "chess" or "pgn" not in p:
>             continue
>         cor = "brancas" if p["white"]["username"].lower() == USUARIO.lower() else "pretas"
>         resultado = p["white" if cor == "brancas" else "black"]["result"]
>         pontos = 1 if resultado == "win" else 0.5 if resultado in EMPATES else 0
>         lado = quem_abriu_vantagem(p["pgn"])
>         vantagem = "ninguém" if lado == "ninguém" else "eu" if lado == cor else "adversário"
>         linhas.append({"cor": cor, "vantagem": vantagem, "pontos": pontos * 100})
>
> df = pd.DataFrame(linhas)
> print(df.groupby("cor")["pontos"].agg(["count", "mean"]).round())
> print(df.groupby(["cor", "vantagem"])["pontos"].agg(["count", "mean"]).round())
> ```

## A parte que pensa

O `python-chess` refaz a partida lance a lance. A função devolve o **primeiro** lado que manteve a vantagem:

```python
def quem_abriu_vantagem(pgn):
    """Primeiro lado com 3 pontos a mais durante dois lances de cada jogador."""
    partida = chess.pgn.read_game(io.StringIO(pgn))
    tabuleiro = partida.board()
    seguidos = {"brancas": 0, "pretas": 0}
    for lance in partida.mainline_moves():
        tabuleiro.push(lance)
        s = saldo(tabuleiro)
        seguidos["brancas"] = seguidos["brancas"] + 1 if s >= 3 else 0
        seguidos["pretas"] = seguidos["pretas"] + 1 if s <= -3 else 0
        for lado, vezes in seguidos.items():
            if vezes == 4:
                return lado
    return "ninguém"
```

**Preveja antes de rodar:** por que o contador volta a zero quando a vantagem some?

> [!success]- Resposta
> Numa troca, um jogador captura e o outro recaptura logo depois. Por um instante, alguém parece ter uma peça a mais. Exigir **quatro meios-lances seguidos** separa a troca da vantagem de verdade.

## Cuidado com a conclusão

> [!warning] Três limites
> - **Andar junto não é causar.** Quem joga melhor ganha material *e* ganha a partida. A tabela mostra o que acompanha a vitória, não uma receita.
> - **Amostra pequena engana.** Minha melhor abertura de pretas fez 50% em 47 partidas, com margem de cerca de **14 pontos** para mais ou para menos. Pode ser sorte.
> - **Material não é tudo.** A soma não vê ataque ao rei nem posição. Para isso, é preciso um motor, como o [Stockfish](https://stockfishchess.org/).

> [!tip]- De onde vem a margem de 14 pontos
> É a margem de erro de uma proporção, com 95% de confiança. O cálculo é aproximado, porque trata cada partida como vitória ou derrota:
>
> ```python
> import math
>
> partidas = 47
> taxa = 0.50
> margem = 1.96 * math.sqrt(taxa * (1 - taxa) / partidas)
> print(f"{margem:.0%}")  # 14%
> ```
>
> Com 815 partidas, a margem cai para cerca de 3 pontos.

## Pratique

- [ ] Rode os dois scripts com o seu usuário.
- [ ] Troque `"rapid"` por `"blitz"` e compare.
- [ ] Mude a vantagem de 3 para 5 pontos. O que você espera que aconteça com os 88%?

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **meça antes de decidir o que treinar.**

- ⬆️ **De onde vem:** [[Analise de dados com pandas|Análise de dados com pandas]], com a filtragem e a agregação usadas aqui
- ⬅️ **Apoia:** [[Caminhos com pathlib]], que encontra os arquivos de cada mês

## Referências

- [API pública do Chess.com](https://www.chess.com/news/view/published-data-api)
- [Documentação do python-chess](https://python-chess.readthedocs.io/)
- [pandas: agrupar com `groupby`](https://pandas.pydata.org/docs/user_guide/groupby.html)

Testado com Python 3.12, python-chess 2.1 e pandas 3.1.
