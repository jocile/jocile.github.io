---
title: Sistema bancário em Python
date: 2026-12-24
draft: false
tags:
  - projetos/nota
  - python
tecnologias: Python
atualizado: 2026-12-24
repositorio: https://github.com/jocile/sistema-bancario
turmas:
  - "[[turmas/programador de sistema/index|Programador de Sistemas (sugerido)]]"
description: Um caixa eletrônico no terminal resolvido em quatro versões, do código em sequência às classes, com exercícios para a aula.
---

> [!abstract] O projeto
> Um caixa eletrônico no terminal que deposita, saca e mostra o extrato. O mesmo problema foi resolvido em etapas, para mostrar **por que** se organiza um programa conforme ele cresce. Código em [jocile/sistema-bancario](https://github.com/jocile/sistema-bancario).

Regras do banco: só valores positivos, saque de até R$ 500,00, no máximo 3 saques por execução e nunca acima do saldo.

## Como executar

Só é preciso ter o Python instalado. Testado com Python 3.12 no Windows:

```bash
git clone https://github.com/jocile/sistema-bancario.git
cd sistema-bancario
python desafio.py
python desafio_v2.py
python desafio_v3_poo.py
python __main__.py
```

Em `desafio.py`, digite `d` para depositar, `s` para sacar, `e` para o extrato e `q` para sair. Em `desafio_v2.py`, a saída é `x`. Nas versões com classes, crie primeiro um usuário (`nu`) e uma conta (`nc`).

## As versões

| Arquivo | O que muda | Situação |
| --- | --- | --- |
| `desafio.py` | tudo em um laço, com variáveis e uma lista para o extrato | funciona |
| `desafio_v2.py` | funções, cadastro de usuários e de contas | funciona |
| `desafio_v3_poo.py` | classes, herança e classe abstrata | funciona |
| `__main__.py` e `MyApp/` | as mesmas classes separadas em módulos | funciona |

## Tecnologias e decisões

- Python puro, sem bibliotecas externas.
- Os dados ficam na memória e se perdem ao fechar o programa.
- Na versão com classes, `Deposito` e `Saque` implementam a mesma classe abstrata, `Transacao`. Assim, o cliente realiza qualquer transação do mesmo jeito (**polimorfismo**).
- `ContaCorrente` herda de `Conta` e acrescenta o limite por saque e a quantidade de saques.

![[diagrama-sistema-bancario.png]]

## Use em aula

**Turma:** [[turmas/programador de sistema/index|Programador de Sistemas]], junto da aula [[uc1.18 - Programação Orientada a Objetos]]. Tempo estimado: 1h30.

- [ ] Em `desafio.py`, digite `abc` como valor de um depósito. **Pronto quando** o programa mostra uma mensagem e volta ao menu.
- [ ] Volte à versão com defeito, com `git switch --detach 1674d34`. No Windows, rode `desafio_v3_poo.py`, crie um usuário e uma conta e faça um depósito. Leia a mensagem de erro, ache a linha e corrija. **Pronto quando** um depósito de 1000 e três saques de 100 deixam R$ 700,00, e o quarto saque é recusado.
- [ ] Em `desafio_v2.py`, todas as contas usam o mesmo saldo. **Pronto quando** cada conta tem o seu.

> [!warning] A resposta está no site
> A versão corrigida está no próprio repositório, na branch `main`. Tente antes de abrir.

## Origem e créditos

Desafio da trilha Python da [DIO](https://github.com/digitalinnovationone/trilha-python-dio/). A versão `desafio_v3_poo.py` segue de perto a solução publicada pela DIO nesse repositório.
