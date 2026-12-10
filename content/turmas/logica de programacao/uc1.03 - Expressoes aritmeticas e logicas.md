---
title: "uc1.03 - Expressões aritméticas e lógicas"
date: 2026-11-30
draft: false
tags:
  - logica/aulas/uc1
  - python
  - expressoes
  - senac
description: "Expressões aritméticas e lógicas em Python: operadores, precedência, comparações e operadores lógicos, aplicados ao total e ao troco do caixa da cantina."
uc: 1
aula: 3
---

> [!abstract] Resumo da aula
> Nesta aula, a turma aprendeu a **calcular** com os valores guardados em variáveis. Escrevemos expressões aritméticas para o total e o troco do caixa da cantina, expressões lógicas que respondem `True` ou `False` e aprendemos a prever o resultado antes de executar, com o apoio do teste de mesa.

Na [[uc1.02 - Variaveis constantes e primeiros programas|Aula 2]], aprendemos a guardar informações em variáveis. Agora vamos **combinar** esses valores com operadores para produzir novos resultados.

## Retomando o caso da cantina

Na aula 2, você calculou em papel o total e o troco de três pedidos. Agora, reescreva cada cálculo como uma **expressão** que o Python consiga resolver, por exemplo `2 * 6.50 + 5.00`. Escreva também a pergunta "o cliente pagou o suficiente?" como uma expressão de verdadeiro ou falso.

| Pedido | Itens | Valor pago |
| --- | --- | --- |
| A | 2 salgados a R\$ 6,50 e 1 suco a R\$ 5,00 | R\$ 20,00 |
| B | 3 pães de queijo a R\$ 4,00 e 1 café a R\$ 3,50 | R\$ 15,00 |
| C | 2 almoços a R\$ 18,90 | R\$ 40,00 |

> [!success]- Respostas
>
> | Pedido | Total | Troco | Pagou o suficiente? |
> | --- | --- | --- | --- |
> | A | `2 * 6.50 + 1 * 5.00` (18.0) | `20 - 18.0` (2.0) | `20 >= 18.0` (True) |
> | B | `3 * 4.00 + 1 * 3.50` (15.5) | não há troco | `15 >= 15.5` (False) |
> | C | `2 * 18.90` (37.8) | `40 - 37.8` | `40 >= 37.8` (True) |
>
> Ao executar o troco do pedido C, o Python mostra `2.200000000000003`. Veja a explicação em "Números reais e pequenas imprecisões".

## Expressões aritméticas

Os **operadores aritméticos** representam as operações da matemática.

| Operador | Operação | Exemplo | Resultado |
| --- | --- | --- | --- |
| `+` | adição | `2 + 3` | `5` |
| `-` | subtração | `5 - 3` | `2` |
| `*` | multiplicação | `2 * 4` | `8` |
| `/` | divisão (sempre resulta em `float`) | `7 / 2` | `3.5` |
| `//` | divisão inteira (só o quociente) | `7 // 2` | `3` |
| `%` | resto da divisão | `7 % 2` | `1` |
| `**` | potência | `2 ** 3` | `8` |

> [!tip] Raiz quadrada
> Não existe um operador de raiz. Para a raiz quadrada, eleve a `0.5`: `9 ** 0.5` resulta em `3.0`.

### Divisão inteira e resto

`//` e `%` servem para repartir. Por exemplo, para saber quantas notas de R\$ 10 cabem em R\$ 37 e quanto sobra:

```python
print(37 // 10)    # 3
print(37 % 10)     # 7
```

### Ordem de resolução

Quando uma expressão tem vários operadores, o Python segue uma **ordem de prioridade**:

1. Parênteses, começando pelos mais internos.
2. Potência (`**`).
3. Multiplicação e divisão (`*`, `/`, `//`, `%`), da esquerda para a direita.
4. Soma e subtração (`+`, `-`), da esquerda para a direita.

Antes de executar, **preveja** o resultado de cada linha:

```python
print(2 + 3 * 4)       # 14
print((2 + 3) * 4)     # 20
print(2 * 3 ** 2)      # 18
print(10 - 4 - 3)      # 3
```

### Funções que ajudam nas contas

Uma função recebe um valor entre parênteses e devolve um resultado, que entra na expressão.

| Função | O que faz | Exemplo | Resultado |
| --- | --- | --- | --- |
| `abs(x)` | valor absoluto (sem sinal) | `abs(-34)` | `34` |
| `int(x)` | parte inteira, descartando a parte decimal | `int(34.567)` | `34` |
| `round(x, n)` | arredonda para `n` casas decimais | `round(2.5678, 2)` | `2.57` |

## Números reais e pequenas imprecisões

> [!warning] Cuidado com os centavos
> O computador guarda números reais de forma aproximada, então algumas contas mostram uma pequena diferença:
>
> ```python
> print(0.1 + 0.2)           # 0.30000000000000004
> print(40 - 2 * 18.90)      # 2.200000000000003
> ```
>
> Para valores em dinheiro, **arredonde** o resultado:
>
> ```python
> print(round(40 - 2 * 18.90, 2))    # 2.2
> ```

## Expressões lógicas

Uma **expressão lógica** compara valores e resulta em `True` (verdadeiro) ou `False` (falso).

### Operadores de comparação

| Operador | Significa | Exemplo | Resultado |
| --- | --- | --- | --- |
| `==` | igual a | `5 == 5` | `True` |
| `!=` | diferente de | `5 != 3` | `True` |
| `>` | maior que | `10 > 5` | `True` |
| `<` | menor que | `10 < 5` | `False` |
| `>=` | maior ou igual a | `15 >= 15.5` | `False` |
| `<=` | menor ou igual a | `3 <= 3` | `True` |

> [!warning] `=` não é `==`
> Um sinal `=` **guarda** um valor em uma variável (`pago = 20`). Dois sinais `==` **comparam** dois valores (`pago == 20`).

Primeiro as contas, depois a comparação: em `2 * 4 == 24 / 3`, o Python resolve `8 == 8.0` e responde `True`.

### Operadores lógicos

Os **operadores lógicos** combinam resultados de verdadeiro ou falso.

| Operador | Significa | Resulta em `True` quando... |
| --- | --- | --- |
| `and` | e (conjunção) | as **duas** condições são verdadeiras |
| `or` | ou (disjunção) | **pelo menos uma** condição é verdadeira |
| `not` | não (negação) | a condição é falsa (inverte o valor) |

| A | B | `A and B` | `A or B` | `not A` |
| --- | --- | --- | --- | --- |
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |

Prever antes de rodar:

```python
print(10 > 5)               # True
print(10 == 5 + 5)          # True
print(5 > 3 and 2 > 4)      # False
print(5 > 3 or 2 > 4)       # True
print(not (5 > 3))          # False
print(2 < 5 and 15 / 3 == 5)    # True
```

### Prioridade entre todos os operadores

Em uma expressão que mistura contas, comparações e operadores lógicos, a ordem é:

1. Parênteses, começando pelos mais internos.
2. Potência (`**`).
3. Multiplicação e divisão (`*`, `/`, `//`, `%`).
4. Soma e subtração (`+`, `-`).
5. Comparações (`==`, `!=`, `>`, `<`, `>=`, `<=`).
6. `not`.
7. `and`.
8. `or`.

> [!tip] Na dúvida, use parênteses
> `and` é resolvido antes de `or`. Escrever `(a and b) or c` deixa a intenção clara para quem lê.

## O `+` também funciona com texto

Com números, `+` soma. Com texto, `+` **junta** os textos (concatenação):

```python
print("2" + "3")              # 23
print(2 + 3)                  # 5
print("Ana" + " " + "Silva")  # Ana Silva
```

## Teste de mesa e estrutura sequencial

> [!info] Estrutura sequencial
> Em um programa, os comandos são executados **de cima para baixo**, na ordem em que aparecem, um depois do outro.

Acompanhe o valor de cada variável depois de cada linha do caixa:

```python
preco = 6.50
qtd = 2
total = preco * qtd
total = total + 5
pago = 20
troco = pago - total
suficiente = pago >= total
```

| Linha executada | preco | qtd | total | pago | troco | suficiente |
| --- | --- | --- | --- | --- | --- | --- |
| `preco = 6.50` | 6.5 | | | | | |
| `qtd = 2` | 6.5 | 2 | | | | |
| `total = preco * qtd` | 6.5 | 2 | 13.0 | | | |
| `total = total + 5` | 6.5 | 2 | 18.0 | | | |
| `pago = 20` | 6.5 | 2 | 18.0 | 20 | | |
| `troco = pago - total` | 6.5 | 2 | 18.0 | 20 | 2.0 | |
| `suficiente = pago >= total` | 6.5 | 2 | 18.0 | 20 | 2.0 | True |

## Pratique no Colab: o caixa da cantina

Use o notebook da aula no Google Colab ([[Python com Colab]]). Comece pelo nível que preferir e avance quando concluir.

> [!todo] Nível 1: completar o código
>
> ```python
> preco_salgado = 6.50
> qtd_salgado = 2
> preco_suco = 5.00
> total = ______
> pago = float(input("Valor pago: "))
> troco = ______
> suficiente = ______
> print("Total:", total)
> print("Troco:", troco)
> print("Pagou o suficiente?", suficiente)
> ```

> [!todo] Nível 2: escrever do zero
> Escreva um programa que leia o **preço**, a **quantidade** e o **valor pago**, e mostre o total, o troco e se o cliente pagou o suficiente (`True` ou `False`).

> [!success]- Possível solução do nível 2
>
> ```python
> preco = float(input("Preço do item: "))
> quantidade = int(input("Quantidade: "))
> pago = float(input("Valor pago: "))
> total = preco * quantidade
> troco = pago - total
> suficiente = pago >= total
> print("Total:", total)
> print("Troco:", troco)
> print("Pagou o suficiente?", suficiente)
> ```
>
> Quando o cliente paga menos que o total, o troco fica negativo. Na próxima aula, o programa vai aprender a tomar uma decisão nesse caso.

> [!todo] Nível 3: três itens e taxa de serviço
> Acrescente um terceiro item e uma **taxa de serviço de 10%**, guardada em uma constante (`TAXA_SERVICO = 0.10`). Mostre o total arredondado com `round(total, 2)`.
>
> > [!success] Solução no Colab [aula3.ipynb - Colab](https://colab.research.google.com/drive/1LzEVWxX_v41uaFRv2DW5bagCEOttmHlp?usp=sharing)

Depois, compare o resultado do programa com os cálculos que você fez em papel na aula 2 e anote o que mudou.

## Exercícios para treinar

### A. Calcule à mão e confira no Colab

Resolva cada expressão no papel, seguindo a ordem de prioridade, e depois confira executando.

1. `3 ** 2 - 4 / 2 + abs(5 - 3 * 5) / 2`
2. `(A / B - int(A / B) + abs(C)) ** 3`, com `A = 5`, `B = 10` e `C = -4`
3. `3 + (27 // 3) * ((3 % D + 0.5) * 2)`, com `D = 1.5`
4. `not 2 ** 3 < 4 ** 2 or abs(int(-15 / 2)) < 10`
5. `3 * (C / 4 + 5) < -8 * 3 + (15 % 8 - 3) or 5 ** 2 > int(C * 0.7)`, com `C = 20`
6. `not L or True and abs(C) >= A // A`, com `L = False`, `C = -3.5` e `A = 4`

> [!success]- Respostas
>
> 1. `12.0`
> 2. `91.125`
> 3. `12.0`
> 4. `True`
> 5. `True`
> 6. `True`

### B. Problemas para programar

Escreva um programa para cada problema, com entrada de dados e uma saída com mensagem clara.

1. Ler dois números e mostrar a **soma**.
2. Ler três números e mostrar a **soma**, a **média** e o **produto**.
3. Ler os catetos de um triângulo retângulo e mostrar a **hipotenusa**.
4. Ler o raio de uma esfera e mostrar o **comprimento** (`2 * PI * R`), a **área** (`PI * R ** 2`) e o **volume** (`4 / 3 * PI * R ** 3`). Use uma constante `PI = 3.14159`.
5. Ler o **preço de compra** de uma mercadoria e mostrar o **preço de venda** para obter um lucro de 30%.
6. Ler uma temperatura em graus Celsius e mostrar em Fahrenheit (`C * 9 / 5 + 32`) e em Kelvin (`C + 273.15`).

> [!success]- Dicas e conferência
>
> - **3**: `hipotenusa = (a ** 2 + b ** 2) ** 0.5`. Com catetos 3 e 4, o resultado é `5.0`.
> - **4**: com raio 3, os resultados são aproximadamente 18,85 (comprimento), 28,27 (área) e 113,10 (volume).
> - **5**: `venda = compra * 1.30`. Com compra de 10, a venda é `13.0`.
> - **6**: com 25 °C, os resultados são `77.0` °F e `298.15` K.

### C. Três versões da média de quatro notas

Veja três jeitos de resolver o mesmo problema: calcular a média de quatro notas lidas do usuário. Digite e execute cada versão.

**Versão 1:** mostra o resultado direto.

```python
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
n4 = float(input("Nota 4: "))
print((n1 + n2 + n3 + n4) / 4)
```

**Versão 2:** guarda o resultado em uma variável.

```python
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
n4 = float(input("Nota 4: "))
media = (n1 + n2 + n3 + n4) / 4
print(media)
```

**Versão 3:** guarda o resultado e mostra uma mensagem que explica o número.

```python
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
n4 = float(input("Nota 4: "))
media = (n1 + n2 + n3 + n4) / 4
print("A média aritmética do aluno nas quatro notas é", media)
```

> [!question] Qual é a melhor?
> As três funcionam. A versão 3 é a mais clara: a variável `media` pode ser reaproveitada depois, e a mensagem diz ao usuário o que o número significa.

### D. Desafios

1. **Média das médias.** Leia nove números inteiros. Calcule a média dos três primeiros, a dos três seguintes e a dos três últimos. Mostre as três médias e a média das três médias.
2. **Concatenar.** Leia dois textos e junte-os em uma terceira variável.
3. **Trocar valores.** Leia dois números inteiros, `a` e `b`, e troque o conteúdo de uma variável pelo da outra. Depois da troca, `a` deve ter o valor que era de `b`, e vice-versa.

> [!success]- Soluções
> **1. Média das médias** (com os números de 1 a 9, as médias são `2.0`, `5.0` e `8.0`, e a média das médias é `5.0`):
>
> ```python
> n1 = int(input("Número 1: "))
> n2 = int(input("Número 2: "))
> n3 = int(input("Número 3: "))
> n4 = int(input("Número 4: "))
> n5 = int(input("Número 5: "))
> n6 = int(input("Número 6: "))
> n7 = int(input("Número 7: "))
> n8 = int(input("Número 8: "))
> n9 = int(input("Número 9: "))
> media1 = (n1 + n2 + n3) / 3
> media2 = (n4 + n5 + n6) / 3
> media3 = (n7 + n8 + n9) / 3
> mmedia = (media1 + media2 + media3) / 3
> print("Média dos três primeiros:", media1)
> print("Média dos três seguintes:", media2)
> print("Média dos três últimos:", media3)
> print("Média das médias:", mmedia)
> ```
>
> **2. Concatenar:**
>
> ```python
> a = input("Primeiro texto: ")
> b = input("Segundo texto: ")
> c = a + b
> print(c)
> ```
>
> **3. Trocar valores** (use uma variável auxiliar para não perder um dos valores; lembre-se de que `y = x` guarda uma cópia):
>
> ```python
> a = int(input("Valor de a: "))
> b = int(input("Valor de b: "))
> aux = a
> a = b
> b = aux
> print("a =", a, "e b =", b)
> ```

## Erros comuns

- Usar `=` quando a intenção é comparar (o correto é `==`).
- Esquecer o `*` (escrever `2(6.50)` em vez de `2 * 6.50`).
- Ignorar a ordem de prioridade: `2 + 3 * 4` é 14, e não 20.
- Usar vírgula como separador decimal (`6,50`). Em Python é ponto.
- Calcular com o valor do `input()` sem converter para número.
- Misturar `and` e `or` sem parênteses e se surpreender com o resultado.
- Esperar que `//` seja raiz: ele é a divisão inteira. Para a raiz quadrada, use `** 0.5`.

## Para revisar

> [!question] Perguntas
>
> 1. Qual o resultado de `2 + 3 * 4`? E de `(2 + 3) * 4`?
> 2. Qual a diferença entre `/`, `//` e `%`? Dê um exemplo de cada.
> 3. Qual a diferença entre `=` e `==`?
> 4. Qual o resultado de `5 > 3 and 2 > 4`? E de `5 > 3 or 2 > 4`?
> 5. Escreva uma expressão que diga se o cliente pagou o suficiente, usando as variáveis `pago` e `total`.
>
> > [!success]- Respostas
> >
> > 1. `14` e `20`.
> > 2. `/` é a divisão normal (`7 / 2` dá `3.5`), `//` é a divisão inteira (`7 // 2` dá `3`) e `%` é o resto (`7 % 2` dá `1`).
> > 3. `=` guarda um valor em uma variável. `==` compara dois valores e resulta em `True` ou `False`.
> > 4. `False` e `True`.
> > 5. `pago >= total`.

## Próxima aula

Na [[uc1.04 - Estruturas condicionais e fechamento do caixa|próxima aula]], o programa vai **tomar decisões**: com as estruturas condicionais (`if`, `elif` e `else`), o caixa vai agir de um jeito quando o cliente pagou o suficiente e de outro quando não pagou, e vai aplicar um desconto nas compras maiores.
