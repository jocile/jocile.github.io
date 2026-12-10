---
title: uc1.04 - Estruturas condicionais e fechamento do caixa
date: 2026-12-01
draft: false
tags:
  - logica/aulas/uc1
  - python/condicionais
  - senac
description: "Estruturas condicionais em Python: if, elif e else, aplicados ao caixa da cantina com desconto, pagamento insuficiente e troco."
uc: 1
aula: 4
---

> [!abstract] Resumo da aula
> Nesta aula, o programa passa a **tomar decisões**. Com as estruturas condicionais (`if`, `elif` e `else`), o caixa da cantina aplica o desconto quando a compra é grande, recusa o pagamento insuficiente e calcula o troco. No fim, o caixa está completo.

Na [[uc1.03 - Expressoes aritmeticas e logicas|Aula 3]], aprendemos a escrever expressões que resultam em `True` ou `False`, como `pago >= total`. Agora vamos usar esse resultado para **escolher o que o programa faz**.

## Retomando o caso da cantina

A cantina definiu as regras do caixa:

1. Se o total da compra for **maior que R\$ 50,00**, o cliente recebe **10% de desconto**.
2. Se o valor pago for **menor** que o total (já com o desconto), o pagamento é **insuficiente** e o caixa mostra quanto falta.
3. Caso contrário, o caixa calcula o **troco**.

Escreva essas regras em português, com suas palavras, e simule em papel os pedidos abaixo. Anote o total final e o que o caixa deve mostrar para cada um.

| Pedido | Itens | Valor pago |
| --- | --- | --- |
| A | 2 salgados a R\$ 6,50 e 1 suco a R\$ 5,00 | R\$ 20,00 |
| B | 3 pães de queijo a R\$ 4,00 e 1 café a R\$ 3,50 | R\$ 15,00 |
| C | 2 almoços a R\$ 18,90 | R\$ 40,00 |
| D | 4 almoços a R\$ 18,90 | R\$ 100,00 |

> [!success]- Respostas
>
> - **A**: total R\$ 18,00, sem desconto. Troco de R\$ 2,00.
> - **B**: total R\$ 15,50. Pagamento insuficiente: faltam R\$ 0,50.
> - **C**: total R\$ 37,80, sem desconto. Troco de R\$ 2,20.
> - **D**: total R\$ 75,60. Como passa de R\$ 50,00, há desconto de R\$ 7,56 e o total final é R\$ 68,04. Troco de R\$ 31,96.

## Estruturas condicionais

> [!info] Estrutura condicional
> Uma **estrutura condicional** (ou de seleção, ou ainda de decisão) faz o programa escolher um caminho a partir de uma **condição**, que é uma expressão lógica com resultado `True` ou `False`.
>
> Ela aparece em três formas: **simples** (só o `if`), **composta** (`if` e `else`) e **encadeada** (`elif` ou um `if` dentro de outro).

### `if`: executar só se a condição for verdadeira

```python
total = 18
pago = 20

if pago >= total:
    print("Pagamento aceito")
```

Observe três detalhes:

- A condição vem depois do `if` e termina com **dois-pontos** (`:`).
- As linhas que dependem da condição ficam **recuadas** (4 espaços). Esse recuo forma o **bloco** do `if`.
- Se a condição for falsa, o bloco é ignorado e o programa segue adiante.

> [!warning] A indentação faz parte do código
> Em Python, o recuo define o que pertence ao `if`. Se esquecer o recuo, o Python mostra um `IndentationError`.

### `else`: o caminho contrário

```python
total = 18
pago = 15

if pago >= total:
    print("Pagamento aceito")
else:
    print("Pagamento insuficiente")
```

O `else` não tem condição: ele executa quando a condição do `if` é falsa.

### `elif`: mais de duas possibilidades

Use `elif` ("senão, se") para testar outra condição quando a anterior for falsa. O Python testa de cima para baixo e executa **só o primeiro bloco** cuja condição for verdadeira.

```python
media = 6

if media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")
```

### A ordem das condições importa

Antes de executar, **preveja** o que este programa mostra:

```python
media = 8

if media >= 5:
    print("Recuperação")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")
```

> [!success]- Resposta
> Mostra `Recuperação`, e a nota 8 deveria ser aprovada. A primeira condição (`media >= 5`) já é verdadeira, então o Python executa esse bloco e **ignora** o `elif`. Coloque a condição mais restrita primeiro (`media >= 7`).

### Cobrir todos os casos

Um programa precisa tratar **todas** as possibilidades. Preveja o que este programa mostra quando o usuário digita `0`:

```python
valor = float(input("Digite um número: "))

if valor > 0:
    print("Foi digitado um valor positivo:", valor)
if valor < 0:
    print("Foi digitado um valor negativo:", valor)
```

> [!success]- Resposta
> Não mostra **nada**. O zero não é positivo nem negativo, então nenhuma condição é verdadeira e o programa termina em silêncio. Esse é o tipo de falha que só aparece quando testamos o valor do limite.

A correção é prever o terceiro caso. Com `elif` e `else`, o Python escolhe exatamente um caminho:

```python
valor = float(input("Digite um número: "))

if valor > 0:
    print("Foi digitado um valor positivo:", valor)
elif valor < 0:
    print("Foi digitado um valor negativo:", valor)
else:
    print("Foi digitado o valor zero")
```

### Validar a entrada

Antes de usar um dado, confira se ele **faz sentido**. Por exemplo, uma nota só vale de 0 a 10:

```python
nota = float(input("Nota (de 0 a 10): "))

if nota >= 0 and nota <= 10:
    print("Nota válida")
else:
    print("Nota inválida")
```

Em Python, a condição também pode ser escrita como `0 <= nota <= 10`, do jeito que se escreve na matemática.

Repare que o `else` já representa o **contrário** da condição. Escrever o contrário à mão, com outro `if`, dá mais trabalho e pode dar errado:

```python
nota = float(input("Nota (de 0 a 10): "))

if nota >= 0 and nota <= 10:
    print("Nota válida")
if nota < 0 and nota > 10:
    print("Nota inválida")
```

> [!warning] O contrário de `and` é `or`
> O segundo `if` acima **nunca** é verdadeiro, pois nenhuma nota é menor que 0 e maior que 10 ao mesmo tempo. Uma nota `11` não recebe resposta nenhuma. O contrário correto seria `nota < 0 or nota > 10`. Quando as duas condições são opostas, use `else`.

Teste os valores dos limites: `0`, `10`, `-1`, `10.5` e um valor do meio, como `5`.

### Condições combinadas e encadeadas

Dá para usar `and`, `or` e `not` na condição:

```python
total = 75.6
pago = 100

if total > 50 and pago >= total:
    print("Compra grande paga")
```

Também dá para colocar um `if` **dentro** de outro (condições encadeadas):

```python
idade = 20
tem_documento = True

if idade >= 18:
    if tem_documento:
        print("Entrada liberada")
    else:
        print("Falta o documento")
else:
    print("Menor de idade")
```

## O fluxo do caixa

Antes de programar, desenhe o caminho que o caixa segue. Um **fluxograma** mostra as decisões:

```mermaid
flowchart TD
    A(["Início"]) --> B[/"Ler o total e o valor pago"/]
    B --> C{"Total maior que 50?"}
    C -- "Sim" --> D["Aplicar desconto de 10%"]
    C -- "Não" --> E{"Pago menor que o total?"}
    D --> E
    E -- "Sim" --> F["Mostrar quanto falta"]
    E -- "Não" --> G["Calcular e mostrar o troco"]
    F --> H(["Fim"])
    G --> H
```

## O caixa completo

Agora o caixa em Python. Leia com atenção a **ordem**: o desconto vem antes da conferência do pagamento, porque ele muda o total.

```python
TAXA_DESCONTO = 0.10
LIMITE_DESCONTO = 50

total = float(input("Total da compra: "))
pago = float(input("Valor pago: "))

if total > LIMITE_DESCONTO:
    desconto = total * TAXA_DESCONTO
    total = total - desconto
    print("Desconto de 10% aplicado.")

if pago < total:
    falta = total - pago
    print("Pagamento insuficiente. Faltam R$", round(falta, 2))
else:
    troco = pago - total
    print("Total a pagar:", round(total, 2))
    print("Troco:", round(troco, 2))
```

Veja as saídas para os pedidos de papel (informando o total e o valor pago):

| Pedido | Total | Pago | Saída |
| --- | --- | --- | --- |
| A | 18.0 | 20 | `Total a pagar: 18.0` e `Troco: 2.0` |
| B | 15.5 | 15 | `Pagamento insuficiente. Faltam R$ 0.5` |
| C | 37.8 | 40 | `Total a pagar: 37.8` e `Troco: 2.2` |
| D | 75.6 | 100 | `Desconto de 10% aplicado.`, `Total a pagar: 68.04` e `Troco: 31.96` |

> [!tip] Teste os casos de borda
> A regra diz "**maior que** R\$ 50,00". Um pedido de exatamente `50.0` **não** recebe desconto. Se o programa usasse `>=`, ele daria desconto a esse pedido. Teste sempre os valores nos limites das regras.

> [!warning] A ordem dos `if` muda o resultado
> Se o programa conferisse o pagamento **antes** de aplicar o desconto, o cliente do pedido D que pagasse R\$ 70,00 seria recusado (70 é menor que 75,60), embora o total final de R\$ 68,04 fosse coberto.

## Da sequência à decisão

Antes do `if`, um programa só sabia seguir a sequência de cima para baixo. Quando a conta dependia da **categoria** do cliente, a saída era mostrar **todas** as respostas e deixar a pessoa escolher a que servia. Veja o exemplo da cantina: o desconto é de 15% para alunos e de 5% para visitantes.

**Sem decisão:** o programa mostra os dois resultados.

```python
total = float(input("Total da compra: "))
print("Total com desconto de aluno:", round(total * 0.85, 2))
print("Total com desconto de visitante:", round(total * 0.95, 2))
```

**Com decisão:** o programa pergunta o tipo de cliente e mostra só o resultado que se aplica.

```python
total = float(input("Total da compra: "))
tipo = input("Tipo de cliente (aluno ou visitante): ")

if tipo == "aluno":
    print("Total com desconto de aluno:", round(total * 0.85, 2))
elif tipo == "visitante":
    print("Total com desconto de visitante:", round(total * 0.95, 2))
else:
    print("Tipo de cliente inválido")
```

O `else` final cuida de uma resposta que não está prevista. Isso se chama **validar a entrada**.

> [!warning] Texto também se compara com `==`, mas maiúsculas contam
> `"Aluno" == "aluno"` resulta em `False`. Para ignorar a diferença, converta o texto digitado para minúsculas com `.lower()`:
>
> ```python
> tipo = input("Tipo de cliente (aluno ou visitante): ").lower()
> ```

## Pratique no Colab: o caixa com decisões

Use o notebook da aula no Google Colab ([[Python com Colab]]). Em pares (piloto e navegador), trocando de função a cada 20 minutos. Comece pelo nível que preferir.

> [!todo] Nível 1: completar o código
>
> ```python
> TAXA_DESCONTO = 0.10
> total = float(input("Total da compra: "))
> pago = float(input("Valor pago: "))
> if total ______ 50:
>     total = total - total * TAXA_DESCONTO
> if pago ______ total:
>     print("Pagamento insuficiente")
> ______:
>     print("Troco:", round(pago - total, 2))
> ```

> [!success]- Resposta do nível 1
> As lacunas são `>`, `<` e `else`.

> [!todo] Nível 2: caixa a partir de preço e quantidade
> Escreva um programa que leia o **preço** e a **quantidade** de um item e o **valor pago**. Calcule o total, aplique o desconto de 10% quando o total passar de R\$ 50,00 e mostre o troco ou quanto falta.

> [!success]- Possível solução do nível 2
>
> ```python
> TAXA_DESCONTO = 0.10
> preco = float(input("Preço do item: "))
> quantidade = int(input("Quantidade: "))
> pago = float(input("Valor pago: "))
> total = preco * quantidade
> if total > 50:
>     total = total - total * TAXA_DESCONTO
> if pago < total:
>     print("Pagamento insuficiente. Faltam R$", round(total - pago, 2))
> else:
>     print("Total a pagar:", round(total, 2))
>     print("Troco:", round(pago - total, 2))
> ```
>
> > [!success] Solução no [Google Colab](https://colab.research.google.com/drive/1n69SE2CgNSEFPdo-6SqVEpNinpi2r6qV?usp=sharing)

> [!todo] Nível 3: forma de pagamento
> Peça também a **forma de pagamento** (`dinheiro` ou `cartao`). No cartão, o programa só confirma o valor cobrado, sem troco. Em dinheiro, calcula o troco ou mostra quanto falta. Use `elif` ou condições encadeadas.

Depois, teste o caixa com os pedidos A, B, C e D e com um **pedido de borda criado por outra dupla** (por exemplo, um total de exatamente R\$ 50,00). Compare com o que você previu em papel e anote o que mudou.

## Exercícios para treinar

1. Leia um número inteiro e mostre se ele é **par** ou **ímpar**.
2. Leia o nome e a idade de uma pessoa. Se a idade não estiver entre 0 e 120, mostre `Idade inválida`. Caso contrário, mostre o nome, a idade e a faixa: `INFANTIL` (de 0 a 10 anos), `JOVEM` (de 11 a 17) ou `ADULTO` (acima de 17).
3. Leia três notas, calcule a média e mostre `Aprovado` (7 ou mais), `Recuperação` (de 5 até menos de 7) ou `Reprovado`.
4. Leia dois números e mostre o **maior**. Se forem iguais, avise.
5. Leia um ano e diga se ele é **bissexto**. Um ano é bissexto quando é divisível por 4 e não por 100, ou quando é divisível por 400.
6. Leia o raio de uma esfera. Se o raio for zero ou negativo, mostre `Raio inválido`. Caso contrário, mostre o volume (`4 / 3 * PI * R ** 3`), com `PI = 3.14159`.
7. Leia dois números inteiros, `a` e `b`, e deixe o **menor em `a`** e o maior em `b`. Troque os valores **só se** `a` for maior que `b`.
8. Leia três números inteiros e mostre o **maior** deles.
9. Leia duas palavras. Se forem iguais, avise. Se forem diferentes, mostre as duas **juntas** (concatenadas).
10. Leia dois números, `a` e `b`, e diga se `a` é **divisível** por `b`. Cuidado: o que acontece quando `b` é zero?
11. Leia uma nota de 0 a 10. Se estiver fora do intervalo, mostre `Nota inválida`. Caso contrário, mostre `Aprovado` (7 ou mais), `Recuperação` (de 5 até menos de 7) ou `Reprovado`.

12. Leia um número inteiro e diga se ele está entre 500 e 1000, entre 1001 e 2000, entre 3000 e 4000 ou **fora** dessas faixas. Teste os limites: `500`, `1000`, `1001`, `2000`, `2001`, `3000` e `4000`.

### Desafios (opcionais, para fazer em casa)

> [!tip] Sem pressa
> Os desafios não fazem parte da prática da aula. Faça-os em casa, no seu ritmo, depois de concluir o caixa e os exercícios de 1 a 12. As soluções ficam recolhidas na seção de respostas.

1. Leia três números e diga se eles podem ser os lados de um **triângulo**. Cada lado precisa ser **menor que a soma dos outros dois**.
2. Se os três números formarem um triângulo, diga se ele é **equilátero** (três lados iguais), **isósceles** (dois lados iguais) ou **escaleno** (todos diferentes).
3. Leia o nome, as três notas e o número de faltas de um aluno e mostre a situação: `APROVADO`, `REPROVADO POR FALTA` ou `REPROVADO POR MÉDIA`. A média para aprovação é 5.0 e o limite é de 17 faltas (regras do exercício). Se o aluno tiver as duas reprovações, mostre a de falta. Guarde esses limites em constantes.

> [!success]- Soluções e dicas
> **1. Par ou ímpar** (o resto da divisão por 2 decide):
>
> ```python
> numero = int(input("Número: "))
> if numero % 2 == 0:
>     print("Par")
> else:
>     print("Ímpar")
> ```
>
> **2. Faixa etária** (a validação vem primeiro e as faixas seguem em ordem crescente):
>
> ```python
> nome = input("Nome: ")
> idade = int(input("Idade: "))
> if idade < 0 or idade > 120:
>     print("Idade inválida")
> elif idade <= 10:
>     print(nome, "-", idade, "anos: INFANTIL")
> elif idade <= 17:
>     print(nome, "-", idade, "anos: JOVEM")
> else:
>     print(nome, "-", idade, "anos: ADULTO")
> ```
>
> **3. Média e situação:**
>
> ```python
> n1 = float(input("Nota 1: "))
> n2 = float(input("Nota 2: "))
> n3 = float(input("Nota 3: "))
> media = (n1 + n2 + n3) / 3
> if media >= 7:
>     print("Aprovado")
> elif media >= 5:
>     print("Recuperação")
> else:
>     print("Reprovado")
> ```
>
> **4.** Compare com `>` e `<` e trate o caso de números iguais no `else`.
>
> **5. Ano bissexto** (os anos 2024 e 2000 são bissextos; 1900 e 2023 não são):
>
> ```python
> ano = int(input("Ano: "))
> if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
>     print("Bissexto")
> else:
>     print("Não bissexto")
> ```
>
> **6. Raio válido** (com raio 3, o volume é `113.1`):
>
> ```python
> PI = 3.14159
> raio = float(input("Raio: "))
> if raio <= 0:
>     print("Raio inválido")
> else:
>     print("Volume:", round(4 / 3 * PI * raio ** 3, 2))
> ```
>
> **7. Troca condicional** (é a troca com variável auxiliar da aula 3, agora dentro de um `if`; esse é o passo básico para **ordenar** valores, o que veremos mais adiante):
>
> ```python
> a = int(input("a: "))
> b = int(input("b: "))
> if a > b:
>     aux = a
>     a = b
>     b = aux
> print("a =", a, "e b =", b)
> ```
>
> **8. Maior de três** (a condição usa `and` e `>=` para tratar empates):
>
> ```python
> x = int(input("Primeiro número: "))
> y = int(input("Segundo número: "))
> z = int(input("Terceiro número: "))
> if x >= y and x >= z:
>     maior = x
> elif y >= x and y >= z:
>     maior = y
> else:
>     maior = z
> print("O maior é", maior)
> ```
>
> **9. Palavras iguais ou juntas:**
>
> ```python
> a = input("Primeira palavra: ")
> b = input("Segunda palavra: ")
> if a == b:
>     print("As palavras são iguais")
> else:
>     print(a + b)
> ```
>
> **10. Divisível por** (confira o zero **antes** de usar `%`, senão o Python interrompe o programa com `ZeroDivisionError`):
>
> ```python
> a = int(input("a: "))
> b = int(input("b: "))
> if b == 0:
>     print("Não existe divisão por zero")
> elif a % b == 0:
>     print("a é divisível por b")
> else:
>     print("a não é divisível por b")
> ```
>
> **11. Nota com validação** (a validação vem primeiro, e as faixas vêm da mais alta para a mais baixa):
>
> ```python
> nota = float(input("Nota (de 0 a 10): "))
> if nota < 0 or nota > 10:
>     print("Nota inválida")
> elif nota >= 7:
>     print("Aprovado")
> elif nota >= 5:
>     print("Recuperação")
> else:
>     print("Reprovado")
> ```
>
> **12. Faixas de números** (as faixas têm lacunas, como 2001 a 2999, que caem no `else`; por isso o enunciado pede números inteiros):
>
> ```python
> numero = int(input("Número: "))
> if 500 <= numero <= 1000:
>     print("Entre 500 e 1000")
> elif 1001 <= numero <= 2000:
>     print("Entre 1001 e 2000")
> elif 3000 <= numero <= 4000:
>     print("Entre 3000 e 4000")
> else:
>     print("Fora das faixas")
> ```
>
> **Desafio 1. Triângulo** (os valores 3, 4 e 5 formam um triângulo; 1, 2 e 5 não):
>
> ```python
> a = float(input("Lado 1: "))
> b = float(input("Lado 2: "))
> c = float(input("Lado 3: "))
> if a < b + c and b < a + c and c < a + b:
>     print("Formam um triângulo")
> else:
>     print("Não formam um triângulo")
> ```
>
> **Desafio 2. Tipo do triângulo** (condições encadeadas: o `if` de dentro só roda se os lados formam um triângulo):
>
> ```python
> a = float(input("Lado 1: "))
> b = float(input("Lado 2: "))
> c = float(input("Lado 3: "))
> if a < b + c and b < a + c and c < a + b:
>     if a == b and b == c:
>         print("Equilátero")
>     elif a == b or a == c or b == c:
>         print("Isósceles")
>     else:
>         print("Escaleno")
> else:
>     print("Não formam um triângulo")
> ```
>
> **Desafio 3. Situação do aluno:**
>
> ```python
> MEDIA_MINIMA = 5.0
> LIMITE_FALTAS = 17
>
> nome = input("Nome do aluno: ")
> n1 = float(input("Nota 1: "))
> n2 = float(input("Nota 2: "))
> n3 = float(input("Nota 3: "))
> faltas = int(input("Número de faltas: "))
> media = (n1 + n2 + n3) / 3
>
> if faltas > LIMITE_FALTAS:
>     situacao = "REPROVADO POR FALTA"
> elif media < MEDIA_MINIMA:
>     situacao = "REPROVADO POR MÉDIA"
> else:
>     situacao = "APROVADO"
> print(nome, "-", situacao)
> ```

## Erros comuns

- Usar `=` no lugar de `==` na condição (`if pago = total:` dá erro de sintaxe).
- Esquecer os **dois-pontos** no fim do `if`, do `elif` ou do `else`.
- Escrever à mão a condição contrária e errar (`and` no lugar de `or`): algum valor não cai em nenhum caminho. Prefira o `else`.
- Esquecer de testar os valores dos limites, como o zero ou o valor exato da regra.
- Esquecer o recuo do bloco, ou recuar com quantidades diferentes de espaços.
- Colocar o `elif` na **ordem errada** e o primeiro teste capturar casos que deveriam cair em outro.
- Usar vários `if` seguidos quando a intenção era `if`, `elif` e `else`: com `if` separados, mais de um bloco pode executar.
- Comparar texto sem pensar nas maiúsculas: `"Aluno" == "aluno"` é `False`. Use `.lower()` para padronizar.
- Comparar o valor do `input()` sem converter para número: `idade >= 18` dá erro se `idade` ainda for texto.

## Para revisar

> [!question] Perguntas
>
> 1. Para que serve uma estrutura condicional?
> 2. Qual a diferença entre `if`, `elif` e `else`?
> 3. Por que a ordem das condições no `elif` importa? Dê um exemplo.
> 4. No caixa, por que o desconto é aplicado antes de conferir o pagamento?
> 5. Qual deve ser a saída do caixa para um total de `50.0` e um valor pago de `60`?
> 6. Por que é melhor usar `else` do que escrever a condição contrária em outro `if`?
>
> > [!success]- Respostas
> >
> > 1. Para o programa escolher um caminho a partir de uma condição que resulta em `True` ou `False`.
> > 2. `if` executa o bloco se a condição for verdadeira, `elif` testa outra condição quando as anteriores foram falsas, e `else` executa quando nenhuma condição foi verdadeira.
> > 3. O Python executa só o primeiro bloco verdadeiro. Se `media >= 5` vier antes de `media >= 7`, a média 8 cai no primeiro bloco e é classificada como recuperação.
> > 4. Porque o desconto muda o total, e o pagamento deve ser conferido contra o total final.
> > 5. `Total a pagar: 50.0` e `Troco: 10.0`, porque 50 não é maior que 50 e, por isso, não há desconto.
> > 6. O `else` é sempre o contrário da condição do `if`. Escrever o contrário à mão pode deixar valores sem resposta, como uma nota `11` quando se troca `or` por `and`.

## Próxima aula

O caixa agora decide, mas atende **um pedido por vez**. E se a cantina tiver 30 pedidos na fila? Na [[uc1.05 - Estruturas de repeticao|próxima aula]], vamos aprender as **estruturas de repetição**, que fazem o programa repetir um trecho quantas vezes for preciso.
