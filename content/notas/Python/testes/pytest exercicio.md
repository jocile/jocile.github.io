---
title: "Exercício com pytest: cadastro de clientes"
date: '2026-09-17'
updated: 2026-12-30
draft: false
tags:
  - python/testes
  - python/pytest
  - tdd
description: "Exercício guiado de TDD com pytest: escrever o teste, ver falhar e só então criar o cadastro de clientes do mini-banco, com validação de CPF e data."
Parent: "[[Python e TDD]]"
Challenger: "[[unittest exercicio]]"
Child: "[[Testes com mock]]"
---

> [!abstract] Resumo
> Vamos criar o cadastro de clientes do **mini-banco** começando pelos testes. Em duas rodadas, você escreve o teste, **vê falhar** e só então faz o código passar. A terceira rodada é sua.

## Prepare a pasta

```text
mini_banco/
├── banco/
│   ├── __init__.py
│   └── cliente.py
└── tests/
    ├── __init__.py
    └── test_cliente.py
```

Os arquivos `__init__.py` ficam vazios. Deixe `cliente.py` para depois. Instale com `pip install pytest`, de preferência em um [[Praticando ambientes virtuais|ambiente virtual]].

> [!info] TDD
> *Test-Driven Development*, ou desenvolvimento guiado por testes: **vermelho** (o teste falha), **verde** (o código mínimo passa) e **refatorar** (melhorar sem quebrar).

## Rodada 1: o CPF

O banco só aceita CPF no formato `000.000.000-00`. Escreva em `tests/test_cliente.py`:

```python
import pytest

from banco.cliente import Cliente


def test_cria_cliente():
    cliente = Cliente("Maria Souza", "123.456.789-09", "15/05/1985")

    assert cliente.nome == "Maria Souza"
    assert cliente.cpf == "123.456.789-09"


@pytest.mark.parametrize("cpf", [
    "12345678909",      # sem pontos e traço
    "123.456.789-0A",   # letra no lugar do número
    "",
])
def test_recusa_cpf_fora_do_formato(cpf):
    with pytest.raises(ValueError):
        Cliente("Maria Souza", cpf, "15/05/1985")
```

- **`parametrize`** roda o mesmo teste uma vez para cada CPF da lista.
- **`pytest.raises`** passa só se o erro acontecer.

> [!question] Preveja antes de rodar
> Na pasta `mini_banco`, rode `python -m pytest`. Qual erro aparece?

> [!success]- Resposta
> `ModuleNotFoundError: No module named 'banco.cliente'`. É o **vermelho**: o teste pede algo que ainda não existe.

Agora o código mínimo, em `banco/cliente.py`:

```python
import re


class Cliente:
    def __init__(self, nome, cpf, nascimento):
        if not re.fullmatch(r"\d{3}\.\d{3}\.\d{3}-\d{2}", cpf):
            raise ValueError("CPF fora do formato 000.000.000-00")

        self.nome = nome
        self.cpf = cpf
        self.nascimento = nascimento
```

Rode de novo: `4 passed`. **Verde.**

A expressão `\d{3}\.\d{3}\.\d{3}-\d{2}` descreve o formato do CPF:

| Trecho | Significa |
| --- | --- |
| `\d{3}` | três números |
| `\.` | um ponto de verdade; sem a barra, o ponto vale qualquer caractere |
| `-\d{2}` | um traço e dois números |

O `re.fullmatch` exige que o texto **inteiro** siga o formato.

## Rodada 2: a data de nascimento

Acrescente ao arquivo de testes:

```python
@pytest.mark.parametrize("nascimento", [
    "15-05-1985",   # separador errado
    "31/02/2020",   # dia que não existe
    "15/05/2999",   # data no futuro
])
def test_recusa_nascimento_invalido(nascimento):
    with pytest.raises(ValueError):
        Cliente("Maria Souza", "123.456.789-09", nascimento)
```

O resultado é `3 failed, 4 passed`. Tente fazer passar antes de abrir a solução.

> [!tip]- Dica
> `datetime.strptime(texto, "%d/%m/%Y")` já gera `ValueError` quando a data não existe ou está em outro formato. Falta só conferir o futuro.

> [!success]- Solução
> Importe no topo e acrescente a conferência antes de `self.nome`:
>
> ```python
> from datetime import datetime
>
>         data = datetime.strptime(nascimento, "%d/%m/%Y")
>         if data > datetime.now():
>             raise ValueError("Data de nascimento no futuro")
> ```
>
> Resultado: `7 passed`.

> [!warning] Armadilhas
> - **Formato certo não é CPF de verdade.** `111.111.111-99` passa neste teste. Para conferir os dois últimos dígitos, é preciso fazer a conta deles.
> - **Teste que nunca falhou não prova nada.** Se ele nasceu verde, estrague o código de propósito e veja se ele reclama.
> - **Não use CPF de pessoas reais** em testes nem no GitHub.

## Rodada 3: sua vez

Maria digitou o CPF errado, e o banco precisa corrigir. Crie `cliente.atualizar_cpf(novo_cpf)`, começando por **dois testes**:

- [ ] um CPF no formato certo substitui o antigo;
- [ ] um CPF fora do formato gera `ValueError` **e o antigo continua lá**.

> [!success]- Solução
> Os testes:
>
> ```python
> def test_troca_o_cpf():
>     cliente = Cliente("Maria Souza", "123.456.789-09", "15/05/1985")
>
>     cliente.atualizar_cpf("987.654.321-00")
>
>     assert cliente.cpf == "987.654.321-00"
>
>
> def test_cpf_errado_nao_apaga_o_antigo():
>     cliente = Cliente("Maria Souza", "123.456.789-09", "15/05/1985")
>
>     with pytest.raises(ValueError):
>         cliente.atualizar_cpf("987")
>
>     assert cliente.cpf == "123.456.789-09"
> ```
>
> A regra do CPF agora serve a dois lugares, então ela sai do `__init__` e vira uma função. É a etapa de **refatorar**:
>
> ```python
> def conferir_cpf(cpf):
>     if not re.fullmatch(r"\d{3}\.\d{3}\.\d{3}-\d{2}", cpf):
>         raise ValueError("CPF fora do formato 000.000.000-00")
> ```
>
> No `__init__`, troque o `if` por `conferir_cpf(cpf)` e crie o método na classe:
>
> ```python
>     def atualizar_cpf(self, novo_cpf):
>         conferir_cpf(novo_cpf)
>         self.cpf = novo_cpf
> ```
>
> Resultado: `9 passed`.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **o teste vem antes do código, porque só vale o teste que você já viu falhar.**

- ⬆️ **De onde vem:** [[Python e TDD]], que mostra o ciclo vermelho, verde e refatorar com o `unittest`
- ➡️ **Contesta:** [[unittest exercicio|Exercício com unittest]], que faz o caminho contrário: primeiro a classe, depois os testes
- ⬇️ **Leva a:** [[Testes com mock]], para quando o código depender de internet ou de outra coisa que muda sozinha

## Referências

- [Como parametrizar testes](https://docs.pytest.org/en/stable/how-to/parametrize.html), documentação do pytest, em inglês
- [Boas práticas de organização](https://docs.pytest.org/en/stable/explanation/goodpractices.html), documentação do pytest, em inglês
