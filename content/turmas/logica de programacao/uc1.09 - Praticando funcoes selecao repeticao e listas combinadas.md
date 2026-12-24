---
title: "uc1.09 - Praticando funções: seleção, repetição e listas combinadas"
date: 2026-12-10
draft: false
tags:
  - logica/aulas/uc1
  - python/funcoes
  - boas-praticas
  - senac
description: "Praticando funções em grupo com condições, laços e listas: escrever, testar e melhorar o código uns dos outros, com lista de verificação de qualidade."
uc: 1
aula: 9
---

> [!abstract] Resumo da aula
> Nesta aula, a turma **pratica funções** em grupos. Resolvemos problemas curtos que combinam `if`, laços e listas, escrevemos os testes antes do código, discutimos o que torna um código claro e, no fim, trocamos as soluções entre os grupos para **melhorar o código uns dos outros**.

Na [[uc1.08 - Funcoes procedimentos parametros e retorno|Aula 8]], aprendemos a criar funções com parâmetros e retorno. Hoje a ideia é usar tudo o que já vimos (condições, laços e listas) **dentro** de funções, e aprender a conferir se elas estão certas.

## Como a aula funciona

> [!info] Grupos de 3 pessoas
> Cada grupo tem três papéis, que **trocam a cada problema**:
>
> - **Piloto**: digita o código.
> - **Navegador**: orienta o que escrever e lê o enunciado.
> - **Testador**: escreve os casos de teste e confere os resultados.
>
> O grupo recebe **quatro problemas** e decide por onde começar e como dividir o trabalho. Cada problema pede uma função, e cada função precisa ser **testada** antes de ser dada como pronta. No fim, os grupos **trocam** as soluções e melhoram o código do outro.

## Antes de programar: pense na função

Para cada problema, antes de escrever o `def`, responda três perguntas:

1. **Nome**: que nome diz o que a função faz? (`preco_ingresso`, e não `f1`)
2. **Parâmetros**: que informações a função precisa receber?
3. **Retorno**: que valor ela devolve, e **o que devolve** nos casos inválidos?

Depois, escreva os **casos de teste**: entradas e o resultado esperado. Inclua os **casos de borda**, aqueles que ficam no limite de uma regra (por exemplo, a idade exata em que o preço muda).

### Uma função para conferir os testes

Para não conferir tudo olhando a tela, use uma função que compara o resultado obtido com o esperado:

```python
def conferir(obtido, esperado):
    if obtido == esperado:
        print("OK")
    else:
        print("ERRO: obtido", obtido, "esperado", esperado)

conferir(2 + 2, 4)
conferir(2 + 2, 5)
```

Saída: `OK` e `ERRO: obtido 4 esperado 5`.

> [!warning] Cuidado ao comparar números reais
> Resultados com muitas casas decimais podem diferir por uma pequena imprecisão (`0.1 + 0.2` não é exatamente `0.3`). Nas funções que devolvem números reais, arredonde com `round` antes de comparar.

## Os quatro problemas

Escolham a ordem. Os níveis indicam a dificuldade: 1 é o mais simples e 3 é o mais trabalhoso.

> [!todo] Problema 1 (nível 2): preço do ingresso
> Escreva `preco_ingresso(idade, estudante)`, que devolve o preço do ingresso de um cinema. O preço base é **R\$ 20,00**. As regras são:
>
> - **Gratuito** para quem tem **60 anos ou mais**.
> - **Metade do preço** para quem tem **até 12 anos** ou é **estudante** (`estudante` é `True` ou `False`).
> - Se a pessoa se encaixa em mais de uma regra, vale a **mais vantajosa**.
> - Idade menor que 0 ou maior que 120 é inválida: a função devolve `None`.
>
> | Idade | Estudante | Esperado |
> | --- | --- | --- |
> | 10 | `False` | `10.0` |
> | 30 | `True` | `10.0` |
> | 30 | `False` | `20.0` |
> | 65 | `True` | `0.0` |
> | 12 | `False` | `10.0` |
> | 13 | `False` | `20.0` |
> | 60 | `False` | `0.0` |
> | -1 | `False` | `None` |

> [!todo] Problema 2 (nível 1): soma dos múltiplos
> Escreva `somar_multiplos(limite, divisor)`, que devolve a soma dos números de **1 até `limite`** (inclusive) que são **múltiplos** de `divisor`. Se `divisor` for zero ou negativo, devolve `None`.
>
> | `limite` | `divisor` | Esperado |
> | --- | --- | --- |
> | 10 | 3 | `18` |
> | 10 | 5 | `15` |
> | 9 | 3 | `18` |
> | 2 | 3 | `0` |
> | 10 | 1 | `55` |
> | 10 | 0 | `None` |

> [!todo] Problema 3 (nível 3): remover repetidos
> Escreva `remover_repetidos(lista)`, que devolve uma **nova lista** com os mesmos elementos, na mesma ordem, mas **sem repetições** (fica a primeira ocorrência). A lista recebida **não pode ser alterada**.
>
> | Lista | Esperado |
> | --- | --- |
> | `[3, 1, 3, 2, 1]` | `[3, 1, 2]` |
> | `[5]` | `[5]` |
> | `[2, 2, 2]` | `[2]` |
> | `[]` | `[]` |
> | `["a", "b", "a"]` | `["a", "b"]` |

> [!todo] Problema 4 (nível 2): hóspedes da pousada
> Uma pousada guarda em uma lista a **nacionalidade** de cada hóspede. Escreva `percentual_de(lista, valor)`, que devolve o **percentual** de hóspedes com a nacionalidade `valor`, arredondado em 1 casa decimal. Se a lista estiver vazia, devolve `0.0`.
>
> | Lista | Valor | Esperado |
> | --- | --- | --- |
> | `["italiana", "francesa", "italiana", "brasileira"]` | `"italiana"` | `50.0` |
> | `["italiana", "francesa", "italiana", "brasileira"]` | `"francesa"` | `25.0` |
> | `["italiana", "francesa", "italiana", "brasileira"]` | `"alemã"` | `0.0` |
> | `["italiana"]` | `"italiana"` | `100.0` |
> | `[]` | `"italiana"` | `0.0` |

## Que estrutura usar?

Nos problemas aparecem dados de vários tipos. Para decidir como guardá-los, ajuda perguntar **quantos valores** são e **como se relacionam**:

| Situação | Estrutura | Exemplo |
| --- | --- | --- |
| Um valor só | variável | `preco = 6.50` |
| Vários valores do mesmo tipo e papel | lista | `notas = [7.5, 6.0, 8.0]` |
| Vários valores ligados por posição | listas paralelas | `nomes[i]` e `notas[i]` |
| Um valor que não muda | constante | `PRECO_INGRESSO = 20.00` |

Veja também [[Diagrama de estruturas de dados com Python-]] e [[Condicionais com Python]]. Na aula 11, vamos conhecer o dicionário, que guarda os dados de **um item** juntos, em vez de em listas separadas.

## Qualidade do código

Código que funciona **e** é fácil de ler é mais fácil de testar e de corrigir. Compare:

**Difícil de ler:**

```python
def f(a, b):
    x = a * b
    if x > 50:
        x = x - x * 0.10
    return x
```

**Mais claro:**

```python
TAXA_DESCONTO = 0.10
LIMITE_DESCONTO = 50

def calcular_valor_final(preco, quantidade):
    # aplica o desconto quando o total passa do limite
    total = preco * quantidade
    if total > LIMITE_DESCONTO:
        total = total - total * TAXA_DESCONTO
    return total
```

A segunda versão tem um **nome** que diz o que a função faz, parâmetros com **significado**, **constantes** no lugar de números soltos e um **comentário** que explica o motivo.

> [!tip] Comentário bom explica o porquê
> Um comentário que só repete o código (`# soma 1 ao contador`) atrapalha. Comente o que **não é óbvio**: uma regra do problema, uma decisão, um cuidado.

### Lista de verificação

Use esta lista para avaliar uma função, a sua ou a de outro grupo:

- O **nome** diz o que a função faz?
- Ela faz **uma tarefa só**?
- Usa `return`, e **não** `print`, para devolver o resultado?
- Os **parâmetros** têm nomes claros?
- Há **números soltos** que deveriam ser constantes?
- Foi testada com **casos de borda** e com **entradas inválidas**?
- Há trecho **repetido** que poderia virar outra função?
- Os **comentários** ajudam (explicam o porquê)?

## Revisão entre grupos

> [!todo] Trocar e melhorar
>
> 1. Cada grupo escolhe **uma função** que considera sua melhor solução.
> 2. Os grupos **trocam** as funções.
> 3. Cada grupo usa a **lista de verificação** para avaliar a função recebida e a **melhora** (nome, parâmetros, retorno, comentários, casos que faltam testar).
> 4. A função volta ao grupo de origem **com um comentário**: o que está bom e o que mudou, e por quê.
>
> Ao receber a sua função de volta, leia o comentário e decida o que aceita e o que discute com o outro grupo.

## Soluções dos problemas

> [!success]- Problema 1: preço do ingresso
> A **ordem** dos testes importa: a regra "gratuito" vem antes da regra "metade", para que uma pessoa idosa e estudante pague zero.
>
> ```python
> PRECO_INGRESSO = 20.00
>
> def preco_ingresso(idade, estudante):
>     if idade < 0 or idade > 120:
>         return None
>     elif idade >= 60:
>         return 0.0
>     elif idade <= 12 or estudante:
>         return PRECO_INGRESSO / 2
>     else:
>         return PRECO_INGRESSO
> ```
>
> Esta mesma regra também pode ser escrita com condições **encadeadas** (um `if` dentro de outro):
>
> ```python
> def preco_ingresso(idade, estudante):
>     if idade >= 0 and idade <= 120:
>         if idade >= 60:
>             return 0.0
>         else:
>             if idade <= 12 or estudante:
>                 return PRECO_INGRESSO / 2
>             return PRECO_INGRESSO
>     return None
> ```
>
> As duas dão o mesmo resultado. A primeira é mais curta e fácil de ler.

> [!success]- Problema 2: soma dos múltiplos
>
> ```python
> def somar_multiplos(limite, divisor):
>     if divisor <= 0:
>         return None
>     soma = 0
>     for numero in range(1, limite + 1):
>         if numero % divisor == 0:
>             soma = soma + numero
>     return soma
> ```
>
> O `limite + 1` no `range` faz o `limite` entrar na soma, e a verificação do divisor evita a divisão por zero do `%`.

> [!success]- Problema 3: remover repetidos
>
> ```python
> def remover_repetidos(lista):
>     resultado = []
>     for elemento in lista:
>         if elemento not in resultado:
>             resultado.append(elemento)
>     return resultado
> ```
>
> A função cria uma lista **nova** (`resultado`) e deixa a original como estava. O operador `not in` verifica se o elemento ainda não está na lista nova.

> [!success]- Problema 4: hóspedes da pousada
>
> ```python
> def percentual_de(lista, valor):
>     if len(lista) == 0:
>         return 0.0
>     contador = 0
>     for elemento in lista:
>         if elemento == valor:
>             contador = contador + 1
>     return round(contador * 100 / len(lista), 1)
> ```
>
> A verificação da lista vazia evita a divisão por zero.

> [!success]- Os testes com `conferir`
>
> ```python
> conferir(preco_ingresso(10, False), 10.0)
> conferir(preco_ingresso(30, True), 10.0)
> conferir(preco_ingresso(30, False), 20.0)
> conferir(preco_ingresso(65, True), 0.0)
> conferir(preco_ingresso(12, False), 10.0)
> conferir(preco_ingresso(13, False), 20.0)
> conferir(preco_ingresso(60, False), 0.0)
> conferir(preco_ingresso(-1, False), None)
>
> conferir(somar_multiplos(10, 3), 18)
> conferir(somar_multiplos(10, 5), 15)
> conferir(somar_multiplos(9, 3), 18)
> conferir(somar_multiplos(2, 3), 0)
> conferir(somar_multiplos(10, 1), 55)
> conferir(somar_multiplos(10, 0), None)
>
> conferir(remover_repetidos([3, 1, 3, 2, 1]), [3, 1, 2])
> conferir(remover_repetidos([5]), [5])
> conferir(remover_repetidos([2, 2, 2]), [2])
> conferir(remover_repetidos([]), [])
> conferir(remover_repetidos(["a", "b", "a"]), ["a", "b"])
>
> hospedes = ["italiana", "francesa", "italiana", "brasileira"]
> conferir(percentual_de(hospedes, "italiana"), 50.0)
> conferir(percentual_de(hospedes, "francesa"), 25.0)
> conferir(percentual_de(hospedes, "alemã"), 0.0)
> conferir(percentual_de(["italiana"], "italiana"), 100.0)
> conferir(percentual_de([], "italiana"), 0.0)
> ```
>
> Se as funções estiverem certas, todas as linhas mostram `OK`.
>
> > [!success] Solução no [Google Colab](https://colab.research.google.com/drive/1a7zHmTwsPuPRRd4W7bp2bsnIVsffLEuS?usp=sharing)

## Desafio do grupo (opcional): perfil da turma

Uma coordenação quer conhecer o perfil de quem participa de uma oficina. Leia, para cada participante, o **nome**, a **idade** (de 1 a 120), o **turno** (`manha` ou `tarde`) e se **tem experiência** com programação (`sim` ou `nao`). A leitura termina quando o nome for `fim`. Mostre:

- quantos participantes há em **cada turno**;
- a **idade média** de quem tem experiência;
- o **nome do participante mais novo** que tem experiência.

Cada dado deve ser **validado**: se a resposta for inválida, o programa pede de novo. Organize o código em funções (por exemplo, `ler_idade` e `ler_opcao`).

> [!success]- Possível solução
>
> ```python
> def ler_idade():
>     while True:
>         idade = int(input("Idade (1 a 120): "))
>         if 1 <= idade <= 120:
>             return idade
>         print("Idade inválida.")
>
> def ler_opcao(pergunta, opcoes):
>     while True:
>         resposta = input(pergunta).lower()
>         if resposta in opcoes:
>             return resposta
>         print("Opção inválida. Use:", opcoes)
>
> nomes = []
> idades = []
> turnos = []
> experiencias = []
>
> nome = input("Nome (ou fim): ")
> while nome.lower() != "fim":
>     nomes.append(nome)
>     idades.append(ler_idade())
>     turnos.append(ler_opcao("Turno (manha ou tarde): ", ["manha", "tarde"]))
>     experiencias.append(ler_opcao("Tem experiência (sim ou nao): ", ["sim", "nao"]))
>     nome = input("Nome (ou fim): ")
>
> print("Manhã:", turnos.count("manha"), "| Tarde:", turnos.count("tarde"))
>
> soma = 0
> quantidade = 0
> mais_novo = -1
> for i in range(len(nomes)):
>     if experiencias[i] == "sim":
>         soma = soma + idades[i]
>         quantidade = quantidade + 1
>         if mais_novo == -1 or idades[i] < idades[mais_novo]:
>             mais_novo = i
>
> if quantidade == 0:
>     print("Ninguém tem experiência")
> else:
>     print("Idade média de quem tem experiência:", round(soma / quantidade, 1))
>     print("Mais novo com experiência:", nomes[mais_novo])
> ```
>
> A função `ler_opcao` devolve só quando a resposta é válida, e o `in` confere se ela está na lista de opções. A variável `mais_novo` guarda o **índice** do participante, e `-1` significa que ainda não há ninguém.

## Erros comuns

- **Começar pelo código** em vez de pelos casos de teste, e só descobrir os limites da regra no fim.
- **Testar só o caso comum** e esquecer os casos de borda e as entradas inválidas.
- **Ordem errada das condições**: no ingresso, testar `idade <= 12 or estudante` antes de `idade >= 60` faz o idoso estudante pagar metade em vez de zero.
- **Usar `print` no lugar de `return`**: a função mostra o valor, mas o teste com `conferir` recebe `None`.
- **Alterar a lista recebida** quando o problema pede uma lista nova.
- **Dividir sem checar o divisor ou a lista vazia**, o que causa `ZeroDivisionError`.
- **Nomes sem significado** (`f`, `x`, `lista2`), que dificultam a revisão do colega.
- **Revisar só o que está errado**: a revisão também diz o que está **bom**, para o grupo saber o que manter.

## Para revisar

> [!question] Perguntas
>
> 1. Por que é útil escrever os casos de teste **antes** do código?
> 2. O que é um caso de borda? Dê um exemplo do problema do ingresso.
> 3. Por que, no `preco_ingresso`, a regra "gratuito" vem antes da regra "metade"?
> 4. Cite três itens da lista de verificação de qualidade.
> 5. Por que o problema 3 pede uma lista **nova**, sem alterar a original?
> 6. Para que serve a função `conferir`?
>
> > [!success]- Respostas
> >
> > 1. Porque obriga a pensar nas regras e nos limites antes de programar, e porque dá uma forma objetiva de saber se a função está certa.
> > 2. É um caso no limite de uma regra. Por exemplo, a idade `12` (ainda paga metade) e a idade `13` (já paga o preço inteiro), ou a idade `60` (já é gratuito).
> > 3. Porque uma pessoa com 60 anos ou mais que também é estudante deve pagar o menor valor. Se a regra da metade viesse antes, ela pagaria metade.
> > 4. Por exemplo: o nome diz o que a função faz, ela faz uma só tarefa e usa `return` em vez de `print`.
> > 5. Porque quem chama a função pode ainda precisar da lista original. Uma função que muda os dados recebidos sem avisar causa erros difíceis de achar.
> > 6. Para comparar o resultado obtido com o esperado e mostrar `OK` ou `ERRO`, evitando conferir tudo à mão.

## Próxima aula

Você agora escreve, testa e melhora funções. Na [[uc1.10 - Desafio do sistema bancario saldo de transacoes|próxima aula]], vamos usar tudo isso em um **desafio**: o saldo de uma conta bancária a partir de uma lista de transações (depósitos e saques), com funções, validações e casos de teste. É o primeiro passo do mini-banco.
