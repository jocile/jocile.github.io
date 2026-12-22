---
title: "Testes com mock"
date: 2026-12-22
draft: false
tags:
  - python/testes
  - python/pytest
description: "Como testar código que depende de internet ou banco de dados usando unittest.mock e pytest-mock."
---

> [!abstract] Resumo
> **Mock** é um dublê: entra no lugar de algo lento ou imprevisível, como um site, durante o teste. Nesta nota testamos uma função que consulta a cotação do dólar **sem usar a internet**.

## O problema: um teste que muda todo dia

O mini-banco mostra o saldo em dólar. Em `cotacao.py`, buscamos a cotação do dia:

```python
import requests

URL = "https://economia.awesomeapi.com.br/json/last/USD-BRL"


def buscar_cotacao():
    resposta = requests.get(URL, timeout=5)
    resposta.raise_for_status()
    return float(resposta.json()["USDBRL"]["bid"])
```

E em `carteira.py`, fazemos a conta:

```python
from cotacao import buscar_cotacao


def saldo_em_dolar(saldo):
    return round(saldo / buscar_cotacao(), 2)
```

> [!question] Preveja
> Qual é o resultado de `saldo_em_dolar(100)`? Dá para escrever um `assert` com esse valor?

> [!success]- Resposta
> Não dá: o valor muda com a cotação, e o teste falha se a internet cair. Queremos testar a **nossa conta**, não o site da cotação.

## O dublê em ação

```powershell
pip install requests pytest pytest-mock
```

```python
from unittest.mock import patch

from carteira import saldo_em_dolar


def test_saldo_em_dolar():
    with patch("carteira.buscar_cotacao", return_value=5.0) as cotacao_falsa:
        assert saldo_em_dolar(100) == 20.0
    cotacao_falsa.assert_called_once_with()
```

Dentro do `with`, `buscar_cotacao` é trocada por um dublê que sempre devolve `5.0`. Fora dele, a função original volta sozinha. A última linha confere que a cotação foi consultada uma única vez.

## Mais limpo com pytest-mock

Com vários dublês, os `with` se acumulam. O plugin `pytest-mock` oferece o `mocker`, que desfaz tudo no fim do teste:

```python
from carteira import saldo_em_dolar


def test_saldo_em_dolar(mocker):
    # Preparar
    cotacao_falsa = mocker.patch("carteira.buscar_cotacao", return_value=5.0)
    # Executar
    resultado = saldo_em_dolar(100)
    # Conferir
    assert resultado == 20.0
    cotacao_falsa.assert_called_once_with()
```

Os três comentários seguem um roteiro útil para qualquer teste: **preparar, executar, conferir** (em inglês, *given, when, then*).

## Simule também os problemas

Difícil é testar a queda do serviço esperando ele cair. Com `side_effect`, o dublê provoca o erro na hora:

```python
import pytest
import requests

from cotacao import buscar_cotacao


def test_le_o_valor_da_resposta(mocker):
    resposta = mocker.Mock(spec=requests.Response)
    resposta.json.return_value = {"USDBRL": {"bid": "5.10"}}
    mocker.patch("cotacao.requests.get", return_value=resposta)

    assert buscar_cotacao() == 5.10


def test_servico_fora_do_ar(mocker):
    mocker.patch("cotacao.requests.get", side_effect=requests.Timeout)

    with pytest.raises(requests.Timeout):
        buscar_cotacao()
```

| Recurso | Para quê |
| --- | --- |
| `return_value` | define o que o dublê devolve |
| `side_effect` | provoca um erro ou devolve valores em sequência |
| `spec` | faz o dublê aceitar só o que o objeto real tem |
| `assert_called_once_with(...)` | confere se foi chamado uma vez, com aqueles argumentos |

## Armadilhas e contrapontos

> [!warning] Troque onde é usado, não onde foi criado
> `patch("cotacao.buscar_cotacao")` **não** funciona aqui. O `carteira.py` fez `from cotacao import buscar_cotacao` e já tem a sua própria referência. O alvo certo é `"carteira.buscar_cotacao"`.

> [!warning] Mais cuidados
> - **Dublê sem `spec` aceita tudo.** `resposta.jsonn()`, com erro de digitação, passa sem reclamar.
> - **Mock demais testa o próprio mock.** Se o teste só repete o que você programou no dublê, ele não prova nada. Funções puras não precisam de mock.
> - **O dublê não percebe mudanças no serviço real.** Se o site trocar o formato da resposta, seus testes continuam passando. Mantenha alguns **testes de integração**, que usam o serviço de verdade.

## Pratique

- [ ] Teste `saldo_em_dolar(0)`.
- [ ] Faça `saldo_em_dolar` devolver `None` quando o serviço estiver fora do ar e escreva o teste primeiro.
- [ ] Use `side_effect=[5.0, 4.0]` e confira duas chamadas seguidas.

> [!success]- Solução do serviço fora do ar
> ```python
> # carteira.py
> import requests
>
> from cotacao import buscar_cotacao
>
>
> def saldo_em_dolar(saldo):
>     try:
>         return round(saldo / buscar_cotacao(), 2)
>     except requests.RequestException:
>         return None
>
>
> # test_carteira.py
> def test_servico_fora_do_ar(mocker):
>     mocker.patch("carteira.buscar_cotacao", side_effect=requests.Timeout)
>     assert saldo_em_dolar(100) is None
> ```

## Conexões

- **Antes desta:** [[pytest]] · [[unittest]] · [[testes-conceituais|Conceitos de teste]]
- **Aplicação:** [[Autenticacao e autorizacao com Flask]]

## Referências

- [unittest.mock](https://docs.python.org/pt-br/3/library/unittest.mock.html)
- [pytest-mock](https://pytest-mock.readthedocs.io/)
- Estudo inicial a partir das aulas de testes da [DIO](https://www.youtube.com/watch?v=QUuWxyXxhiA)
