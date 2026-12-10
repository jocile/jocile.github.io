---
title: uc1.07 - Pesquisa, ordenação e fechamento do boletim
date: 2026-12-04
draft: false
tags:
  - logica/aulas/uc1
  - python/pesquisa
  - python/ordenacao
  - senac
description: "Pesquisa sequencial e binária, ordenação de listas e fechamento do boletim da turma: achar um aluno pelo nome e mostrar as notas em ordem."
uc: 1
aula: 7
---

> [!abstract] Resumo da aula
> Nesta aula, o boletim da turma aprende a **procurar** e a **ordenar**. Comparamos dois jeitos de pesquisar em uma lista (sequencial e binária), entendemos como uma lista é colocada em ordem e fechamos o boletim: achar a nota de um aluno pelo nome e mostrar as notas em ordem.

Na [[uc1.06 - Listas com repeticao|Aula 6]], o boletim passou a guardar os nomes e as notas em listas. Agora a coordenação quer duas coisas: **achar a nota de um aluno pelo nome** e **ver as notas em ordem**.

## Antes de programar: com cartas

> [!todo] Atividade em grupo (4 pessoas)
> Cada grupo recebe **12 cartas numeradas**, embaralhadas e viradas para cima. Sem nenhuma instrução prévia:
>
> 1. **Encontrem uma carta específica** (o professor diz o número) e anotem como fizeram.
> 2. **Coloquem todas as cartas em ordem** e anotem o método usado.
>
> Depois respondam: quantas cartas vocês olharam até achar a procurada? E se as cartas já estivessem em ordem? Qual método daria menos trabalho com 1.000 cartas?

> [!success]- Conversa de fechamento
>
> - Com as cartas embaralhadas, não há atalho: é preciso olhar uma por uma até achar. No pior caso, todas.
> - Com as cartas **em ordem**, dá para abrir no meio, ver se a procurada está antes ou depois e descartar **metade** das cartas de uma vez. É assim que se procura uma palavra no dicionário.
> - Para ordenar, os grupos costumam escolher uma de duas ideias: ir pegando a menor carta e colocando no início, ou comparar cartas vizinhas e trocar as que estão fora de ordem. As duas viram algoritmos que o Python pode executar.

## Pesquisa sequencial

> [!info] Pesquisa sequencial
> Na **pesquisa sequencial**, olhamos os elementos **um por um**, do primeiro ao último, até encontrar o procurado ou chegar ao fim da lista. Ela funciona em qualquer lista, ordenada ou não.

Procurando um aluno pelo nome:

```python
nomes = ["Ana", "Bia", "Caio", "Dani", "Eva"]
procurado = input("Nome procurado: ")

posicao = -1
for i in range(len(nomes)):
    if nomes[i] == procurado:
        posicao = i
        break

if posicao == -1:
    print("Aluno não encontrado")
else:
    print(procurado, "está no índice", posicao)
```

Com a lista de cima, a busca por `Caio` mostra `Caio está no índice 2`, e a busca por `Zeca` mostra `Aluno não encontrado`.

> [!tip] Por que `-1` para "não achou"?
> O índice `0` é válido (é o primeiro elemento), então não serve para dizer "não encontrei". Por isso começamos `posicao` em `-1`, um índice que não existe como posição de busca. O `break` interrompe a busca assim que o nome é achado, e o resultado é o índice da **primeira** ocorrência.

Com o índice, a nota do aluno está na mesma posição da outra lista: `notas[posicao]`. No pior caso, a pesquisa sequencial compara **todos** os elementos: com 1.000 alunos, são até 1.000 comparações.

## Pesquisa binária

> [!info] Pesquisa binária
> A **pesquisa binária** só funciona em uma lista **já ordenada**. A cada passo, olhamos o elemento do **meio** e descartamos **metade** da lista.

O algoritmo, em passos:

1. Marque o `inicio` (índice 0) e o `fim` (último índice) da parte da lista onde o valor pode estar.
2. Calcule o `meio`: `(inicio + fim) // 2`.
3. Se o elemento do meio é o procurado, **achou**.
4. Se o procurado é **menor** que o elemento do meio, ele só pode estar à esquerda: `fim = meio - 1`.
5. Se é **maior**, só pode estar à direita: `inicio = meio + 1`.
6. Repita a partir do passo 2 enquanto `inicio <= fim`. Se `inicio` passar de `fim`, o valor não existe.

Procurando o `27` na lista ordenada `[3, 8, 12, 15, 21, 27, 30, 41, 56]` (índices de 0 a 8):

| Volta | inicio | fim | meio | `numeros[meio]` | O que acontece |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 8 | 4 | 21 | 27 é maior: `inicio = 5` |
| 2 | 5 | 8 | 6 | 30 | 27 é menor: `fim = 5` |
| 3 | 5 | 5 | 5 | 27 | **achou** no índice 5 |

Foram **3 comparações**. A pesquisa sequencial faria **6** (índices de 0 a 5).

> [!warning] Lista fora de ordem engana a pesquisa binária
> Na lista `[8, 3, 12, 15, 21]`, o valor `3` existe (índice 1). Mas a pesquisa binária olha o meio (`12`), conclui que `3` está à esquerda, olha `8`, e conclui que não existe. A resposta fica **errada**, sem nenhum erro avisando. Ordene a lista **antes** de usar a pesquisa binária.

### Quanto se economiza?

| Elementos na lista | Pesquisa sequencial (pior caso) | Pesquisa binária (pior caso) |
| --- | --- | --- |
| 10 | 10 | 4 |
| 1.000 | 1.000 | 10 |
| 1.000.000 | 1.000.000 | 20 |

Quanto maior a lista, maior a vantagem da pesquisa binária. Em compensação, a lista precisa estar ordenada.

## Ordenação

### Ordenar com o que o Python já tem

```python
notas = [7.5, 6.0, 8.0, 5.5, 9.0]
print(sorted(notas))
print(sorted(notas, reverse=True))
print(notas)
```

O `sorted` **devolve uma lista nova** e deixa a original como estava. O `reverse=True` ordena do maior para o menor. A saída é:

```text
[5.5, 6.0, 7.5, 8.0, 9.0]
[9.0, 8.0, 7.5, 6.0, 5.5]
[7.5, 6.0, 8.0, 5.5, 9.0]
```

Já o método `notas.sort()` ordena a **própria** lista, sem devolver nada.

> [!warning] Ordenar só as notas desalinha os nomes
> No boletim, o aluno de `nomes[2]` é o dono da nota `notas[2]`. Se você usar `notas.sort()`, as notas mudam de posição e os nomes não, e as listas deixam de combinar. Para **apenas mostrar** as notas em ordem, use `sorted(notas)`, que preserva a original. E cuidado: `notas = notas.sort()` faz `notas` virar `None`.

### Como a ordenação funciona por dentro

Um jeito simples é a **ordenação por trocas** (método da bolha): percorra a lista comparando **vizinhos** e troque os que estão fora de ordem. A cada volta, o maior valor "flutua" até o fim.

```python
numeros = [5, 2, 9, 1, 7]
for volta in range(len(numeros) - 1):
    for i in range(len(numeros) - 1 - volta):
        if numeros[i] > numeros[i + 1]:
            aux = numeros[i]
            numeros[i] = numeros[i + 1]
            numeros[i + 1] = aux
print(numeros)
```

Há **um laço dentro de outro**: a cada volta do laço de fora, o de dentro executa por completo. A troca com `aux` é a mesma da aula 4, agora dentro de um `if`. A saída é `[1, 2, 5, 7, 9]`. A lista ao final de cada volta do laço de fora:

| Fim da volta | `numeros` |
| --- | --- |
| 0 | `[2, 5, 1, 7, 9]` |
| 1 | `[2, 1, 5, 7, 9]` |
| 2 | `[1, 2, 5, 7, 9]` |
| 3 | `[1, 2, 5, 7, 9]` |

## Fechar o boletim

Juntando tudo: ler os dados, calcular a média, mostrar as notas em ordem e achar a nota de um aluno pelo nome.

```python
quantidade = int(input("Quantos alunos? "))
nomes = []
notas = []
for i in range(quantidade):
    nomes.append(input("Nome do aluno: "))
    notas.append(float(input("Nota: ")))

media = sum(notas) / len(notas)
print("Média da turma:", round(media, 2))
print("Notas em ordem decrescente:", sorted(notas, reverse=True))

procurado = input("Aluno procurado: ")
posicao = -1
for i in range(len(nomes)):
    if nomes[i] == procurado:
        posicao = i
        break

if posicao == -1:
    print("Aluno não encontrado")
else:
    print(procurado, "tirou", notas[posicao])
```

## Pratique no Colab: o boletim da turma

Use o notebook da aula no Google Colab ([[Python com Colab]]). Em duplas (piloto e navegador), comece pelo nível que preferir.

> [!todo] Nível 1: completar a pesquisa binária
>
> ```python
> numeros = [3, 8, 12, 15, 21, 27, 30, 41, 56]
> procurado = int(input("Número procurado: "))
> inicio = 0
> fim = len(numeros) - 1
> posicao = -1
> while inicio <= fim:
>     meio = (inicio + fim) ______ 2
>     if numeros[meio] == procurado:
>         posicao = meio
>         break
>     elif procurado ______ numeros[meio]:
>         fim = meio ______ 1
>     else:
>         inicio = meio ______ 1
> print("Índice:", posicao)
> ```

> [!success]- Resposta do nível 1
> As lacunas são `//`, `<`, `-` e `+`, nessa ordem. Teste com `27` (índice `5`), com `3` (índice `0`), com `56` (índice `8`) e com `10` (não existe, resultado `-1`).

> [!todo] Nível 2: o boletim completo
> Escreva o boletim com duas listas (`nomes` e `notas`) que leia os dados e mostre a **média**, as notas em **ordem decrescente** e a nota de um **aluno procurado pelo nome**. Trate o aluno inexistente.

> [!todo] Nível 3: contar as comparações
> Adapte a pesquisa **sequencial** e a **binária** para contar quantas comparações cada uma faz (um contador que aumenta a cada elemento examinado). Use uma lista ordenada de 15 números e procure o primeiro, o último, um do meio e um que não existe. Monte uma tabela com os resultados.

> [!success]- Possível solução do nível 3
>
> ```python
> numeros = [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35, 38, 41, 44]
> procurado = int(input("Número procurado: "))
>
> comp_seq = 0
> pos_seq = -1
> for i in range(len(numeros)):
>     comp_seq = comp_seq + 1
>     if numeros[i] == procurado:
>         pos_seq = i
>         break
>
> inicio = 0
> fim = len(numeros) - 1
> comp_bin = 0
> pos_bin = -1
> while inicio <= fim:
>     meio = (inicio + fim) // 2
>     comp_bin = comp_bin + 1
>     if numeros[meio] == procurado:
>         pos_bin = meio
>         break
>     elif procurado < numeros[meio]:
>         fim = meio - 1
>     else:
>         inicio = meio + 1
>
> print("Sequencial:", pos_seq, "com", comp_seq, "comparações")
> print("Binária:", pos_bin, "com", comp_bin, "comparações")
> ```
>
> Com esta lista, o `2` (primeiro) e o `44` (último) são achados na sequencial com 1 e 15 comparações. O `23` (meio) é achado na binária em 1 comparação.
>
> > [!success] Solução no [Google Colab](https://colab.research.google.com/drive/1tj0BmDrnNwgxDZRoIANGouq68m_6W_uz?usp=sharing)

### Apresentação do boletim

Quando terminar, apresente o boletim em **3 minutos** para outra dupla, que faz o papel da coordenação do curso. Mostre:

- o que o programa faz;
- como você organizou os dados (duas listas paralelas) e por que;
- um teste com um aluno **que não existe** e um com a turma de **um só aluno**.

A dupla da coordenação dá um retorno: o programa está claro? O que faltou testar?

## Exercícios para treinar

1. Dada a lista `[12, 7, 30, 5, 18, 41]`, leia 4 números e diga, para cada um, se ele **existe** ou não na lista. Faça com a pesquisa sequencial e depois confira com o operador `in`.
2. Dadas as listas `a = [4, 9, 2, 8]` e `b = [7, 2, 5, 4, 2, 9]`, monte uma lista `c` com a posição (índice) da **primeira** ocorrência de cada elemento de `a` dentro de `b`, ou `-1` se não existir.
3. Leia 6 notas e mostre as **3 maiores**, da maior para a menor.
4. Adapte a ordenação por trocas para ordenar em ordem **decrescente**.
5. Em uma lista ordenada de 15 números, faça a pesquisa binária e mostre **quantas comparações** foram feitas.

> [!success]- Soluções e dicas
> **1. Existe na lista?**
>
> ```python
> lista = [12, 7, 30, 5, 18, 41]
> for k in range(4):
>     numero = int(input("Número: "))
>     achou = False
>     for elemento in lista:
>         if elemento == numero:
>             achou = True
>             break
>     if achou:
>         print(numero, "existe na lista")
>     else:
>         print(numero, "não existe na lista")
> ```
>
> Com o operador `in`, a condição vira `if numero in lista:`.
>
> **2. Posição da primeira ocorrência** (o resultado esperado é `[3, 5, 1, -1]`):
>
> ```python
> a = [4, 9, 2, 8]
> b = [7, 2, 5, 4, 2, 9]
> c = []
> for elemento in a:
>     posicao = -1
>     for i in range(len(b)):
>         if b[i] == elemento:
>             posicao = i
>             break
>     c.append(posicao)
> print(c)
> ```
>
> **3. As três maiores:**
>
> ```python
> notas = []
> for i in range(6):
>     notas.append(float(input("Nota: ")))
> ordenadas = sorted(notas, reverse=True)
> for i in range(3):
>     print(ordenadas[i])
> ```
>
> **4.** Troque o `>` por `<` na comparação `numeros[i] > numeros[i + 1]`. Assim o menor valor flutua para o fim e a lista fica do maior para o menor.
>
> **5.** Use o código do nível 3, só com a parte da pesquisa binária e o contador `comp_bin`.

### Para fazer em casa (opcionais)

1. **Achou e posições.** Dadas `v = [14, 3, 27, 8, 19, 5, 31, 12, 6, 22]` e `dados = [27, 4, 12, 40]`, crie a lista `achou` (`True` ou `False` para cada elemento de `dados`) e a lista `posicoes` (o índice da primeira ocorrência em `v`, ou `-1`).
2. **Nomes e notas juntos.** Dadas as listas `nomes = ["Ana", "Bia", "Caio", "Dani"]` e `notas = [7.5, 9.0, 6.0, 8.0]`, ordene as notas do maior para o menor **mantendo cada nome com a sua nota**.

> [!success]- Soluções
> **6. Achou e posições** (o resultado é `[True, False, True, False]` e `[2, -1, 7, -1]`):
>
> ```python
> v = [14, 3, 27, 8, 19, 5, 31, 12, 6, 22]
> dados = [27, 4, 12, 40]
> achou = []
> posicoes = []
> for dado in dados:
>     posicao = -1
>     for i in range(len(v)):
>         if v[i] == dado:
>             posicao = i
>             break
>     achou.append(posicao != -1)
>     posicoes.append(posicao)
> print(achou, posicoes)
> ```
>
> **7. Ordenar as duas listas juntas** (quando troca uma nota de lugar, troca também o nome):
>
> ```python
> nomes = ["Ana", "Bia", "Caio", "Dani"]
> notas = [7.5, 9.0, 6.0, 8.0]
> for volta in range(len(notas) - 1):
>     for i in range(len(notas) - 1 - volta):
>         if notas[i] < notas[i + 1]:
>             aux = notas[i]
>             notas[i] = notas[i + 1]
>             notas[i + 1] = aux
>             aux = nomes[i]
>             nomes[i] = nomes[i + 1]
>             nomes[i + 1] = aux
> for i in range(len(nomes)):
>     print(nomes[i], notas[i])
> ```
>
> A saída é `Bia 9.0`, `Dani 8.0`, `Ana 7.5` e `Caio 6.0`.

## Erros comuns

- **Pesquisa binária em lista desordenada**: o resultado sai errado, sem nenhum aviso.
- **Usar `0` para "não achou"**: o `0` é um índice válido. Use `-1`.
- **Esquecer `meio - 1` e `meio + 1`**: o `inicio` e o `fim` não se movem, e o laço da pesquisa binária nunca termina.
- **Calcular o `meio` com `/`** em vez de `//`: o resultado é decimal, e o Python mostra `TypeError: list indices must be integers or slices, not float`.
- **Escrever `while inicio < fim`** em vez de `<=`: o último elemento a ser examinado fica de fora.
- **`lista = lista.sort()`**: o `sort` não devolve nada, e a variável vira `None`.
- **Ordenar só as notas** e deixar os nomes para trás, desalinhando as duas listas.
- **Comparar nomes com maiúsculas diferentes**: `Ana` e `ana` são textos diferentes. Se precisar, use `.lower()` nos dois lados.

## Para revisar

> [!question] Perguntas
>
> 1. Como funciona a pesquisa sequencial? Qual o número máximo de comparações em uma lista de 1.000 elementos?
> 2. Que condição a pesquisa binária exige da lista?
> 3. Qual o número máximo de comparações da pesquisa binária em uma lista de 1.000 elementos?
> 4. Por que usamos `-1` para indicar que o valor não foi encontrado?
> 5. Qual a diferença entre `sorted(notas)` e `notas.sort()`?
> 6. Por que ordenar só a lista `notas` desalinha o boletim?
>
> > [!success]- Respostas
> >
> > 1. Examina os elementos um por um, do primeiro ao último, até achar ou acabar a lista. Em 1.000 elementos, até 1.000 comparações.
> > 2. A lista precisa estar **ordenada**.
> > 3. No máximo 10.
> > 4. Porque `0` é um índice válido (o primeiro elemento), e `-1` nunca é resultado de uma pesquisa por posição.
> > 5. `sorted(notas)` devolve uma lista nova e mantém a original. `notas.sort()` ordena a própria lista e devolve `None`.
> > 6. Porque o nome e a nota de cada aluno estão na mesma posição de duas listas diferentes. Se só as notas mudam de lugar, cada nome passa a apontar para a nota de outro aluno.

## Próxima aula

O boletim já guarda, pesquisa e ordena. Mas o código foi crescendo, e a mesma busca foi escrita em vários lugares. Na [[uc1.08 - Funcoes procedimentos parametros e retorno|próxima aula]], vamos aprender as **funções**: trechos de código com nome, que escrevemos uma vez e usamos quantas vezes quisermos, recebendo valores e devolvendo resultados.
