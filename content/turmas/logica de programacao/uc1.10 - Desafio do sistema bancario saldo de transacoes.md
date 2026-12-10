---
title: "uc1.10 - Desafio do sistema bancário: saldo de transações"
date: 2026-12-11
draft: false
tags:
  - logica/aulas/uc1
  - python/funcoes
  - mini-banco
  - senac
description: "Desafio do sistema bancário: calcular o saldo de uma conta a partir de depósitos e saques, com funções, validações e uma tabela de casos de teste."
uc: 1
aula: 10
---

> [!abstract] Resumo da aula
> Nesta aula, começamos o **mini-banco**. O desafio é calcular o saldo de uma conta a partir de uma lista de depósitos e saques, recusando o que não pode ser feito. Antes de programar, **esboçamos as funções no papel**; depois programamos, listamos os **casos de borda** e registramos os resultados em uma **tabela de testes**.

Na [[uc1.09 - Praticando funcoes selecao repeticao e listas combinadas|Aula 9]], praticamos funções em grupos. Agora usamos tudo isso em um projeto que cresce nas próximas aulas: um **sistema bancário em terminal**. Hoje, o saldo e as transações. Na aula 11, as contas como registros. Na aula 12, o extrato em forma de tabela.

## O desafio: saldo de transações

Uma conta tem um **saldo inicial** e uma **lista de transações**. Cada transação é um número:

- **positivo**: um **depósito** (entra dinheiro);
- **negativo**: um **saque** (sai dinheiro), como `-30` para sacar R\$ 30,00;
- **zero**: transação **inválida**.

As regras do banco:

1. O **depósito** é sempre aceito.
2. O **saque** só é aceito se o **saldo atual cobrir o valor**. Sacar exatamente o saldo é permitido, e a conta fica em zero.
3. Uma transação **recusada** (saque sem saldo ou valor zero) **não altera** o saldo, e o banco **conta** quantas foram recusadas.
4. O **saldo inicial** não pode ser negativo. Se for, o resultado é `None`.
5. As transações são processadas **na ordem** da lista, com o saldo atualizado a cada uma.

Exemplo com saldo inicial `50` e as transações `[-80, 40, -80]`:

| Transação | Saldo antes | O que acontece | Saldo depois |
| --- | --- | --- | --- |
| `-80` | 50 | saque maior que o saldo: **recusada** | 50 |
| `40` | 50 | depósito: aceito | 90 |
| `-80` | 90 | saque coberto pelo saldo: aceito | 10 |

O saldo final é `10`, com **1** transação recusada. Repare como a **ordem** importa: o mesmo saque de `-80` foi recusado antes do depósito e aceito depois.

## Antes de programar: o esboço

> [!todo] Em duplas, no papel
>
> 1. Liste as **funções** que o programa vai precisar. Para cada uma, escreva o **nome**, **o que recebe** e **o que devolve**.
> 2. Liste pelo menos **cinco casos de borda**, aqueles que ficam no limite das regras.

> [!success]- Um esboço possível
> **Funções:**
>
> | Função | Recebe | Devolve |
> | --- | --- | --- |
> | `pode_aplicar` | `saldo`, `valor` | `True` se a transação é aceita, `False` se é recusada |
> | `calcular_saldo` | `saldo_inicial`, `transacoes` | o saldo final, ou `None` se o saldo inicial for inválido |
> | `contar_recusadas` | `saldo_inicial`, `transacoes` | quantas transações foram recusadas |
> | `mostrar_resumo` | `saldo_inicial`, `transacoes` | nada (só mostra o resumo na tela) |
>
> **Casos de borda:**
>
> - lista de transações **vazia**;
> - saque **igual** ao saldo (aceito, e a conta zera);
> - saque **maior** que o saldo (recusado);
> - transação de valor **zero**;
> - saldo inicial **negativo**;
> - saldo **zero** e uma tentativa de saque;
> - valores **decimais** (`0.25`);
> - saque recusado **seguido** de um depósito que passa a cobrir um saque posterior.

## Validar as entradas e as regras

Cada regra do banco vira uma **decisão** no código. Três cuidados:

- **Ordem das verificações**: a transação de valor zero é testada **antes** de se pensar em saque ou depósito.
- **O sinal do saque**: o saque é um número **negativo**. Para comparar com o saldo, usamos o seu **valor absoluto** (`abs(valor)`), que tira o sinal.
- **Entrada inválida**: quando a função não consegue calcular (saldo inicial negativo), ela devolve `None`, e **não** `0`. O `0` poderia ser confundido com um saldo real.

> [!info] Comparar com `None`
> Para testar se um resultado é `None`, usamos `is None`: `if saldo is None:`.

## O programa

Lembrando a aula 8: a **regra** de aceitar ou recusar uma transação fica em **um só lugar**, a função `pode_aplicar`, e as demais a usam.

> [!success]- Possível solução
>
> ```python
> def pode_aplicar(saldo, valor):
>     if valor == 0:
>         return False
>     if valor < 0 and abs(valor) > saldo:
>         return False
>     return True
>
> def calcular_saldo(saldo_inicial, transacoes):
>     if saldo_inicial < 0:
>         return None
>     saldo = float(saldo_inicial)
>     for valor in transacoes:
>         if pode_aplicar(saldo, valor):
>             saldo = saldo + valor
>     return round(saldo, 2)
>
> def contar_recusadas(saldo_inicial, transacoes):
>     if saldo_inicial < 0:
>         return None
>     saldo = float(saldo_inicial)
>     recusadas = 0
>     for valor in transacoes:
>         if pode_aplicar(saldo, valor):
>             saldo = saldo + valor
>         else:
>             recusadas = recusadas + 1
>     return recusadas
>
> def mostrar_resumo(saldo_inicial, transacoes):
>     saldo = calcular_saldo(saldo_inicial, transacoes)
>     if saldo is None:
>         print("Saldo inicial inválido")
>     else:
>         print("Saldo inicial:", saldo_inicial)
>         print("Recusadas:", contar_recusadas(saldo_inicial, transacoes))
>         print("Saldo final:", saldo)
>
> mostrar_resumo(50, [-80, 40, -80])
> ```
>
> A saída do exemplo é:
>
> ```text
> Saldo inicial: 50
> Recusadas: 1
> Saldo final: 10.0
> ```
>
> As funções `calcular_saldo` e `contar_recusadas` percorrem a lista do mesmo jeito, mas a regra está só em `pode_aplicar`. Para mudar a regra, mexemos em **uma** função.

## A tabela de testes

Registre cada caso em uma tabela com **o caso**, **o esperado** e **o obtido**. Os casos abaixo cobrem os limites das regras. Preencha a coluna "Obtido" com o resultado do seu programa.

| Caso | Saldo inicial | Transações | Saldo esperado | Recusadas esperadas | Obtido |
| --- | --- | --- | --- | --- | --- |
| Sem transações | 100 | `[]` | `100.0` | 0 | |
| Depósitos e saques normais | 100 | `[50, -30, 20]` | `140.0` | 0 | |
| Saque igual ao saldo | 100 | `[-100]` | `0.0` | 0 | |
| Saque maior que o saldo | 100 | `[-150]` | `100.0` | 1 | |
| Valor zero | 100 | `[0, 10]` | `110.0` | 1 | |
| Recusa e depois depósito | 50 | `[-80, 40, -80]` | `10.0` | 1 | |
| Saldo inicial negativo | -10 | `[5]` | `None` | `None` | |
| Valores decimais | 10.5 | `[0.25, -0.75]` | `10.0` | 0 | |
| Saldo zero e saque | 0 | `[-1]` | `0.0` | 1 | |

> [!tip] Automatize a conferência
> Use a função `conferir` da aula 9 para comparar cada resultado com o esperado:
>
> ```python
> conferir(calcular_saldo(100, []), 100.0)
> conferir(calcular_saldo(100, [50, -30, 20]), 140.0)
> conferir(calcular_saldo(100, [-100]), 0.0)
> conferir(calcular_saldo(100, [-150]), 100.0)
> conferir(calcular_saldo(100, [0, 10]), 110.0)
> conferir(calcular_saldo(50, [-80, 40, -80]), 10.0)
> conferir(calcular_saldo(-10, [5]), None)
> conferir(calcular_saldo(10.5, [0.25, -0.75]), 10.0)
> conferir(calcular_saldo(0, [-1]), 0.0)
>
> conferir(contar_recusadas(100, [-150]), 1)
> conferir(contar_recusadas(100, [0, 10]), 1)
> conferir(contar_recusadas(50, [-80, 40, -80]), 1)
> conferir(contar_recusadas(-10, [5]), None)
> conferir(contar_recusadas(0, [-1]), 1)
> ```

## Pratique no Colab: o saldo da conta

Use o notebook da aula no Google Colab ([[Python com Colab]]). O desafio também está na nota [[Saldo de Transacoes Bancarias]]. Em duplas, comece pelo nível que preferir.

> [!todo] Nível 1: completar a regra
>
> ```python
> def pode_aplicar(saldo, valor):
>     if valor ______ 0:
>         return False
>     if valor < 0 and ______(valor) > saldo:
>         return False
>     return ______
> ```

> [!success]- Resposta do nível 1
> As lacunas são `==`, `abs` e `True`. Teste com `pode_aplicar(100, 50)` (`True`), `pode_aplicar(100, -100)` (`True`), `pode_aplicar(100, -101)` (`False`) e `pode_aplicar(100, 0)` (`False`).

> [!todo] Nível 2: o desafio completo
> Programe `pode_aplicar`, `calcular_saldo`, `contar_recusadas` e `mostrar_resumo` e **registre os resultados na tabela de testes**. Os casos que falharem devem ser **corrigidos** e testados de novo.

> [!todo] Nível 3: o extrato em texto
> Escreva `gerar_extrato(saldo_inicial, transacoes)`, que devolve uma **lista de textos**, uma linha para cada transação: `"Depósito de ... | saldo ..."`, `"Saque de ... | saldo ..."` ou `"Recusada: ..."`. Use `str(valor)` para transformar um número em texto. Na aula 12, o extrato vai virar uma **tabela**.

> [!success]- Possível solução do nível 3
>
> ```python
> def gerar_extrato(saldo_inicial, transacoes):
>     saldo = float(saldo_inicial)
>     linhas = []
>     for valor in transacoes:
>         if pode_aplicar(saldo, valor):
>             saldo = saldo + valor
>             if valor > 0:
>                 linhas.append("Depósito de " + str(valor) + " | saldo " + str(saldo))
>             else:
>                 linhas.append("Saque de " + str(abs(valor)) + " | saldo " + str(saldo))
>         else:
>             linhas.append("Recusada: " + str(valor))
>     return linhas
>
> for linha in gerar_extrato(50, [-80, 40, -80, 0]):
>     print(linha)
> ```
>
> A saída é:
>
> ```text
> Recusada: -80
> Depósito de 40 | saldo 90.0
> Saque de 80 | saldo 10.0
> Recusada: 0
> ```

## Exercícios para ir além

1. **Cheque especial.** O banco passou a permitir um **limite de cheque especial** de R\$ 100,00: o saldo pode ficar negativo até `-100`. Mude o programa. **Quantas funções você precisou alterar?**
2. **Maior depósito.** Escreva `maior_deposito(transacoes)`, que devolve o **maior depósito** da lista, ou `None` se não houver nenhum depósito. Teste com `[50, -30, 20]` (resultado `50`), com `[-5, -1]` e com `[]` (resultado `None` nos dois).

> [!success]- Soluções
> **1. Cheque especial.** Basta alterar **uma** função, a `pode_aplicar`, pois a regra mora só nela. As demais não mudam:
>
> ```python
> LIMITE_CHEQUE = 100
>
> def pode_aplicar(saldo, valor):
>     if valor == 0:
>         return False
>     if valor < 0 and abs(valor) > saldo + LIMITE_CHEQUE:
>         return False
>     return True
> ```
>
> Com saldo `50` e `[-80]`, o saque agora é aceito e o saldo final é `-30.0`. Se a regra estivesse repetida em três lugares, o risco de esquecer um deles seria grande, como vimos na aula 8.
>
> **2. Maior depósito:**
>
> ```python
> def maior_deposito(transacoes):
>     maior = None
>     for valor in transacoes:
>         if valor > 0 and (maior is None or valor > maior):
>             maior = valor
>     return maior
> ```

## Erros comuns

- **Comparar o saque sem o `abs`**: como o saque é negativo, `valor > saldo` nunca é verdadeiro, e qualquer saque, por maior que seja, é aceito.
- **Escrever `>=` no lugar de `>`** na regra do saque: o saque igual ao saldo passaria a ser recusado, e o caso de borda falharia.
- **Atualizar o saldo antes de verificar** se a transação pode ser aplicada.
- **`return` dentro do laço**: devolver o saldo no fim da **primeira** volta, e não depois de percorrer a lista toda.
- **Devolver `0` quando a entrada é inválida**: o `0` pode ser um saldo real. Use `None`.
- **Esquecer a transação de valor zero**, que não é depósito nem saque.
- **Não testar a ordem**: o saque `-80` antes e depois de um depósito dá resultados diferentes.
- **Registrar só os casos que deram certo**: a tabela serve para achar o que **falha**.

## Para revisar

> [!question] Perguntas
>
> 1. Para que serve esboçar as funções no papel antes de programar?
> 2. Por que a comparação do saque usa `abs(valor) > saldo`?
> 3. Um saque exatamente igual ao saldo é aceito ou recusado? Por quê?
> 4. Por que a regra de aceitar ou recusar fica em uma só função (`pode_aplicar`)?
> 5. Por que devolver `None`, e não `0`, quando o saldo inicial é inválido?
> 6. Cite três casos de borda deste desafio.
>
> > [!success]- Respostas
> >
> > 1. Porque obriga a pensar no que cada parte recebe e devolve, evita repetir código e deixa o programa mais fácil de testar.
> > 2. Porque o saque é um número negativo. O valor absoluto tira o sinal e permite comparar com o saldo, que é positivo.
> > 3. É aceito, porque a regra só recusa o saque **maior** que o saldo. A conta fica com saldo zero.
> > 4. Para que uma mudança de regra (como o cheque especial) exija alterar um só lugar e não deixe partes do programa discordando.
> > 5. Porque `0` é um saldo possível. `None` diz claramente que não foi possível calcular.
> > 6. Por exemplo: lista de transações vazia, saque igual ao saldo, valor zero, saldo inicial negativo ou saque recusado seguido de um depósito.

## Próxima aula

Até agora, a conta é só um **número** (o saldo). Um banco precisa guardar **vários dados** de cada cliente: titular, número da conta, saldo. Na [[uc1.11 - Registros com dicionarios criando contas|próxima aula]], vamos aprender os **dicionários**, que guardam os dados de uma conta juntos, e criar o cadastro de contas do mini-banco.
