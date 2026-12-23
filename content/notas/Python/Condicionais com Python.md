---
title: "Condicionais com Python"
date: 2026-09-23
draft: false
tags:
  - python/logica
  - programacao
description: "Como fazer o programa tomar decisões em Python com if, elif, else, expressão ternária e match case, com exercícios resolvidos."
---

> [!abstract] Resumo
> Com **condicionais**, o programa escolhe o que fazer. Vamos decidir se um saque do mini-banco pode sair, comparar as formas de escrever uma decisão e resolver seis exercícios.

## O caixa pode liberar o dinheiro?

> [!todo] Em dupla, no papel
> Um cliente com R$ 500,00 pede um saque. Em quais situações o caixa deve dizer **não**? Escrevam pelo menos duas antes de olhar o código.

```python
saldo = 500.00
saque = 600.00

if saque <= 0:
    print("Digite um valor maior que zero.")
elif saque > saldo:
    print("Saldo insuficiente.")
else:
    saldo = saldo - saque
    print(f"Saque liberado. Saldo: R$ {saldo:.2f}")
```

> [!question] Preveja antes de rodar
> O que aparece na tela? E se o saque for `100.00`? E `500.00`?

> [!success]- Resposta
> - `600.00`: `Saldo insuficiente.`
> - `100.00`: `Saque liberado. Saldo: R$ 400.00`
> - `500.00`: `Saque liberado. Saldo: R$ 0.00`, porque 500 não é **maior** que 500.

## Como o Python decide

```mermaid
flowchart TD
    A["Pedido de saque"] --> B{"saque <= 0?"}
    B -->|sim| C["Pede outro valor"]
    B -->|não| D{"saque > saldo?"}
    D -->|sim| E["Saldo insuficiente"]
    D -->|não| F["Libera o saque"]
```

> [!info] if, elif e else
> - **`if`** (se): testa a primeira condição.
> - **`elif`** (senão, se): só é testado quando as anteriores foram falsas. Pode haver vários.
> - **`else`** (senão): roda quando nenhuma condição foi verdadeira. É opcional.
>
> O Python executa **apenas o primeiro bloco verdadeiro** e pula o resto. O recuo de 4 espaços mostra o que está dentro de cada bloco.

## Uma decisão dentro da outra

Às vezes, uma pergunta só faz sentido depois de outra. É a **condicional aninhada**:

```python
idade = 18
tem_carteira = True

if idade >= 18:
    if tem_carteira:
        print("Pode dirigir")
    else:
        print("Não pode dirigir: falta a carteira de motorista")
else:
    print("Não pode dirigir: é menor de idade")
```

Muitos níveis deixam o código difícil de ler. Quando não precisamos de uma mensagem para cada caso, juntamos as condições com `and`:

```python
if idade >= 18 and tem_carteira:
    print("Pode dirigir")
```

## Decisão em uma linha

A **expressão ternária** escolhe entre dois valores:

```python
idade = 18
status = "maior de idade" if idade >= 18 else "menor de idade"
print(status)
```

O resultado é `maior de idade`. Use quando a condição é simples. Se precisar de mais de uma instrução em cada caso, volte para o `if`.

## Muitas opções: match case

O **`match`** compara um valor com vários padrões. Ele existe desde o Python 3.10 e combina bem com menus:

```python
opcao = "s"

match opcao:
    case "d":
        print("Depósito")
    case "s" | "saque":
        print("Saque")
    case "e":
        print("Extrato")
    case _:
        print("Opção inválida")
```

| Padrão | O que faz |
| --- | --- |
| `case "s" \| "saque"` | aceita um valor **ou** o outro |
| `case n if n > 1000` | guarda o valor em `n` e testa uma condição |
| `case _` | aceita qualquer coisa; fica sempre por último |

> [!question] Quando usar cada um?
> - **`if`**: faixas e condições diferentes entre si, como `saque > saldo`.
> - **`match`**: um mesmo valor comparado com várias opções fixas.

## E quando o usuário digita errado?

Uma condicional não impede o erro de `int("abc")`. Para isso existe o **`try/except`**:

```python
try:
    x = int(input("Digite um número: "))
    y = int(input("Digite outro número: "))
    print("Resultado:", x / y)
except ValueError:
    print("Erro: digite apenas números inteiros")
except ZeroDivisionError:
    print("Erro: não existe divisão por zero")
```

Se algo falha dentro do `try`, o Python pula para o `except` daquele erro. Se nada falha, os `except` são ignorados.

## Armadilhas

> [!warning] Cuidado
> - **`=` guarda, `==` compara.** `if idade = 18:` dá erro de sintaxe.
> - **A ordem importa.** Se `nota >= 5` vier antes de `nota >= 9`, quem tirou 10 cai no primeiro bloco.
> - **`input()` devolve texto.** Sem `int()` ou `float()`, `idade >= 18` dá `TypeError`.
> - **`if opcao == "s" or "saque"` é sempre verdadeiro.** O texto `"saque"` sozinho conta como verdadeiro. Escreva `if opcao in ("s", "saque")`.
> - **Evite `except Exception` para tudo.** Ele esconde defeitos do seu próprio código.

## Pratique

- [ ] **1. Maior de idade.** Leia a idade e diga se a pessoa é maior ou menor de idade.
- [ ] **2. Maior número.** Leia dois números e diga qual é o maior. E se forem iguais?
- [ ] **3. Vogal ou consoante.** Leia uma letra e classifique. O que acontece com "á" e com "7"?
- [ ] **4. Palíndromo.** Leia uma palavra e diga se ela é igual de trás para frente. Teste com "Ana".
- [ ] **5. Peso ideal.** Leia a altura e o sexo e calcule. Homens: `72.7 * altura - 58`. Mulheres: `62.1 * altura - 44.7`.
- [ ] **6. Imposto de Renda.** Calcule o imposto do mês com a tabela de 2026:

| Base de cálculo | Alíquota | Parcela a deduzir |
| --- | --- | --- |
| até R\$ 2.428,80 | isento | - |
| de R\$ 2.428,81 a R\$ 2.826,65 | 7,5% | R\$ 182,16 |
| de R\$ 2.826,66 a R\$ 3.751,05 | 15% | R\$ 394,16 |
| de R\$ 3.751,06 a R\$ 4.664,68 | 22,5% | R\$ 675,49 |
| acima de R\$ 4.664,68 | 27,5% | R\$ 908,73 |

Para simplificar, a base é o salário menos R\$ 607,20 (o desconto simplificado). O imposto é `base * alíquota - parcela`.

> [!warning] Conferir atualização
> A tabela vale para 2026, e o exercício é uma **simplificação**. Desde janeiro de 2026 existe também uma redução que zera o imposto de quem ganha até R\$ 5.000,00 e diminui o de quem ganha até R\$ 7.350,00. Não use este código para conferir um contracheque.

## Soluções

> [!success]- 1. Maior de idade
> ```python
> idade = int(input("Digite a sua idade: "))
> if idade >= 18:
>     print("Você é maior de idade.")
> else:
>     print("Você é menor de idade.")
> ```

> [!success]- 2. Maior número
> ```python
> num1 = float(input("Digite o primeiro número: "))
> num2 = float(input("Digite o segundo número: "))
> if num1 > num2:
>     print("O primeiro número é maior.")
> elif num2 > num1:
>     print("O segundo número é maior.")
> else:
>     print("Os números são iguais.")
> ```

> [!success]- 3. Vogal ou consoante
> ```python
> letra = input("Digite uma letra: ").lower()
> if len(letra) != 1 or not letra.isalpha():
>     print("Digite apenas uma letra.")
> elif letra in "aeiouáéíóúâêôãõà":
>     print("A letra é uma vogal.")
> else:
>     print("A letra é uma consoante.")
> ```
>
> O primeiro teste barra números e textos com mais de uma letra. Sem os acentos na lista, "á" seria tratada como consoante.

> [!success]- 4. Palíndromo
> ```python
> palavra = input("Digite uma palavra: ").lower()
> if palavra == palavra[::-1]:
>     print("A palavra é um palíndromo.")
> else:
>     print("A palavra não é um palíndromo.")
> ```
>
> O `[::-1]` lê o texto de trás para frente. Sem o `.lower()`, "Ana" não passaria, porque `A` e `a` são diferentes.

> [!success]- 5. Peso ideal
> ```python
> altura = float(input("Digite sua altura em metros: "))
> sexo = input("Digite seu sexo (M ou F): ").upper()
>
> if sexo == "M":
>     print(f"Peso ideal: {72.7 * altura - 58:.1f} kg")
> elif sexo == "F":
>     print(f"Peso ideal: {62.1 * altura - 44.7:.1f} kg")
> else:
>     print("Digite M ou F.")
> ```
>
> É uma estimativa para treinar programação, não uma avaliação de saúde.

> [!success]- 6. Imposto de Renda
> ```python
> salario = float(input("Digite o seu salário: "))
> base = salario - 607.20
>
> if base <= 2428.80:
>     imposto = 0
> elif base <= 2826.65:
>     imposto = base * 0.075 - 182.16
> elif base <= 3751.05:
>     imposto = base * 0.15 - 394.16
> elif base <= 4664.68:
>     imposto = base * 0.225 - 675.49
> else:
>     imposto = base * 0.275 - 908.73
>
> print(f"Imposto pela tabela: R$ {imposto:.2f}")
> ```
>
> Com salário de `8000`, o resultado é `R$ 1124.29`. A **parcela a deduzir** existe porque a alíquota maior só vale para a parte do salário que passou de cada faixa.

## Conexões

- **Aula:** [[uc1.04 - logica condicional]]
- **Antes desta:** [[Linguagem Python]]
- **Próxima:** [[repeticoes em python|Repetições em Python]]
- **Mais exercícios:** [[Exercicios de Logica condicional]]
- **Projeto com menu e saque:** [[Desafio sistema bancario]]
- **Mais fontes:** [[Referencias sobre Python]]

## Referências

- [Comandos `if` e `match` (documentação do Python)](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- [Tabelas do Imposto de Renda 2026 (Receita Federal)](https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026)
