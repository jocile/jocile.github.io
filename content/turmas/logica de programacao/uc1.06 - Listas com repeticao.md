---
title: uc1.06 - Listas (vetores) com repetição
date: 2026-12-03
draft: false
tags:
  - logica/aulas/uc1
  - python/listas
  - senac
description: "Listas em Python: criar, acessar por índice e percorrer com for para guardar as notas do boletim e descobrir quem ficou acima da média."
uc: 1
aula: 6
---

> [!abstract] Resumo da aula
> Nesta aula, o programa aprende a **guardar vários valores de uma vez**. Com as listas (vetores) do Python, armazenamos todas as notas da turma, percorremos a lista com `for` e descobrimos quais alunos ficaram acima da média, algo que o programa da aula 5 não conseguia fazer.

Na [[uc1.05 - Estruturas de repeticao|Aula 5]], o programa somava as notas de uma turma de qualquer tamanho, mas descartava cada nota depois de somar. Agora vamos **guardar** as notas para poder usá-las de novo.

## O caso do boletim: quem ficou acima da média?

> [!todo] Antes de continuar
> Pegue o programa da aula 5 que calcula a média da turma e altere-o para mostrar **quantos alunos ficaram acima da média**. Consegue? O que impede?

> [!success]- Resposta
> Não dá com o programa como ele estava. A média só é conhecida depois de ler **todas** as notas, mas a cada volta a variável `nota` guarda só a nota atual, e a anterior se perde. Para comparar cada nota com a média, é preciso **guardar todas as notas**. Uma variável guarda um valor. Uma **lista** guarda vários.

## Listas

> [!info] Lista (vetor)
> Uma **lista** é uma variável que guarda **vários valores em ordem**. Cada valor é um **elemento** e fica em uma **posição**, identificada por um número chamado **índice**. Em outras linguagens, a lista é chamada de **vetor**.

Em Python, a lista é escrita entre colchetes, com os elementos separados por vírgula:

```python
notas = [7.5, 6.0, 8.0, 5.5, 9.0]
nomes = ["Ana", "Bia", "Caio"]
vazia = []
```

### Índices

O primeiro elemento está no índice **0**, o segundo no índice 1, e assim por diante:

| Índice | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Elemento | 7.5 | 6.0 | 8.0 | 5.5 | 9.0 |

O índice `-1` representa o **último** elemento, o `-2` o penúltimo, e assim por diante. A função `len` devolve a quantidade de elementos.

Preveja antes de rodar:

```python
notas = [7.5, 6.0, 8.0, 5.5, 9.0]
print(notas[0])
print(notas[2])
print(notas[-1])
print(len(notas))
```

> [!success]- Resposta
> Mostra `7.5`, `8.0`, `9.0` e `5`, um por linha. O índice do último elemento é `len(notas) - 1`, ou seja, `4`.

> [!warning] O primeiro índice é 0
> A lista com 5 elementos tem os índices de 0 a 4. Se pedir `notas[5]`, o Python interrompe o programa com `IndexError: list index out of range`. Cuidado para não confundir **posição** (a 1ª, a 2ª...) com **índice** (0, 1...).

### Alterar a lista

Uma lista pode crescer, encolher e ter elementos trocados:

- `lista.append(x)` acrescenta `x` no **fim**.
- `lista.insert(i, x)` acrescenta `x` no índice `i`, empurrando os demais.
- `lista.remove(x)` remove a primeira ocorrência do valor `x`.
- `lista.pop()` remove o **último** elemento (com `pop(i)`, remove o do índice `i`).
- `lista[i] = x` troca o elemento do índice `i`.

Preveja o conteúdo da lista depois de cada comando:

```python
notas = [7.5, 6.0, 8.0]
notas.append(9.0)
notas.insert(1, 5.0)
notas.remove(6.0)
notas.pop()
notas[0] = 7.0
print(notas)
```

> [!success]- Resposta
>
> | Comando | `notas` |
> | --- | --- |
> | `notas = [7.5, 6.0, 8.0]` | `[7.5, 6.0, 8.0]` |
> | `notas.append(9.0)` | `[7.5, 6.0, 8.0, 9.0]` |
> | `notas.insert(1, 5.0)` | `[7.5, 5.0, 6.0, 8.0, 9.0]` |
> | `notas.remove(6.0)` | `[7.5, 5.0, 8.0, 9.0]` |
> | `notas.pop()` | `[7.5, 5.0, 8.0]` |
> | `notas[0] = 7.0` | `[7.0, 5.0, 8.0]` |
>
> O `print` mostra `[7.0, 5.0, 8.0]`.

## Percorrer uma lista com `for`

Há dois jeitos de passar por todos os elementos. O primeiro entrega os **valores**:

```python
notas = [7.5, 6.0, 8.0, 5.5, 9.0]
for nota in notas:
    print(nota)
```

O segundo entrega os **índices**, e com o índice dá para acessar também a posição:

```python
for i in range(len(notas)):
    print("Aluno", i + 1, "tirou", notas[i])
```

> [!tip] Qual usar?
> Use o primeiro quando só importa o valor. Use o segundo quando você precisa do **índice**, por exemplo para ligar a nota ao nome do aluno, que está em outra lista na mesma posição.

### Em ordem decrescente

Para percorrer do último para o primeiro, o `range` desce com passo `-1`:

```python
for i in range(len(notas) - 1, -1, -1):
    print(notas[i])
```

O `range(len(notas) - 1, -1, -1)` começa no último índice (4), desce de um em um e para antes do `-1`, ou seja, termina no índice 0.

## Montar a lista com repetição

Juntando o que vimos na aula 5: pergunte a quantidade, crie uma lista **vazia** antes do laço e use `append` a cada nota lida.

```python
quantidade = int(input("Quantos alunos? "))
notas = []
for i in range(quantidade):
    nota = float(input("Nota do aluno: "))
    notas.append(nota)
print(notas)
```

> [!warning] Crie a lista antes do laço
> Se escrever `notas = []` **dentro** do laço, a lista é esvaziada a cada volta e só guarda a última nota. E cuidado: `append` **modifica** a lista e não devolve nada. Escrever `notas = notas.append(nota)` faz `notas` virar `None`.

### Funções prontas

O Python tem funções prontas que trabalham com a lista inteira:

| Função | O que faz | Exemplo com `[7.5, 6.0, 8.0, 5.5, 9.0]` |
| --- | --- | --- |
| `len(lista)` | quantidade de elementos | `5` |
| `sum(lista)` | soma dos elementos | `36.0` |
| `max(lista)` | maior elemento | `9.0` |
| `min(lista)` | menor elemento | `5.5` |

A média da turma é `sum(notas) / len(notas)`, o mesmo valor que o acumulador da aula 5 calculava.

## O boletim completo

Agora o programa guarda as notas e pode comparar cada uma com a média:

```python
quantidade = int(input("Quantos alunos? "))
notas = []
for i in range(quantidade):
    nota = float(input("Nota do aluno: "))
    notas.append(nota)

media = sum(notas) / len(notas)
print("Média da turma:", round(media, 2))
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))

aprovados = 0
acima_da_media = 0
for nota in notas:
    if nota >= 7:
        aprovados = aprovados + 1
    if nota > media:
        acima_da_media = acima_da_media + 1
print("Aprovados:", aprovados)
print("Acima da média:", acima_da_media)
```

Com as notas `7.5`, `6.0`, `8.0`, `5.5` e `9.0`, o programa mostra:

```text
Média da turma: 7.2
Maior nota: 9.0
Menor nota: 5.5
Aprovados: 3
Acima da média: 3
```

> [!tip] Confira a média com um teste de mesa
> A soma é `36.0` e são 5 notas, então a média é `7.2`. As notas acima de 7.2 são `7.5`, `8.0` e `9.0`, e as notas a partir de 7 são as mesmas três. Por isso os dois contadores dão `3` neste exemplo. Teste com `7.0`, `10.0` e `10.0`: a média é `9.0`, e os números ficam diferentes (3 aprovados, mas só 2 acima da média).

## Pratique no Colab: o boletim com listas

Use o notebook da aula no Google Colab ([[Python com Colab]]). Para mais exemplos, veja [[Exemplos de listas em python]]. Em pares (piloto e navegador), comece pelo nível que preferir.

> [!todo] Nível 1: completar o código
>
> ```python
> quantidade = int(input("Quantos alunos? "))
> notas = ______
> for i in range(quantidade):
>     nota = float(input("Nota do aluno: "))
>     notas.______(nota)
> media = ______(notas) / len(notas)
> print("Média da turma:", media)
> ```

> [!success]- Resposta do nível 1
> As lacunas são `[]`, `append` e `sum`.

> [!todo] Nível 2: o boletim do zero
> Escreva um programa que leia as notas da turma e mostre a **média**, a **maior** nota, a **menor** nota, a quantidade de **aprovados** (nota 7 ou mais) e a quantidade de notas **acima da média**.

> [!todo] Nível 3: nomes e notas
> Guarde também o **nome** de cada aluno, em uma segunda lista (`nomes`), na mesma ordem das notas. Ao final, mostre o **nome** de cada aluno que ficou acima da média. Dica: use `for i in range(len(nomes))` e acesse `nomes[i]` e `notas[i]`.

> [!success]- Possível solução do nível 3
>
> ```python
> quantidade = int(input("Quantos alunos? "))
> nomes = []
> notas = []
> for i in range(quantidade):
>     nomes.append(input("Nome do aluno: "))
>     notas.append(float(input("Nota: ")))
>
> media = sum(notas) / len(notas)
> print("Média da turma:", round(media, 2))
> print("Acima da média:")
> for i in range(len(nomes)):
>     if notas[i] > media:
>         print(nomes[i], "-", notas[i])
> ```
>
> As duas listas são **paralelas**: o aluno de `nomes[2]` é o dono da nota `notas[2]`.
>
> > [!success] Solução no [Google Colab](https://colab.research.google.com/drive/1ILE7llk1jMgZUJfJdYTcmn2dXcYdABdX?usp=sharing)

## Exercícios para treinar

Para não gastar a aula digitando, use listas pequenas.

1. Leia 6 números inteiros, monte uma lista e **mostre todos os valores**.
2. Leia 5 números e monte uma segunda lista com os mesmos valores em **ordem inversa**. Mostre as duas listas lado a lado (um valor de cada por linha).
3. Leia 5 nomes e mostre-os na **ordem inversa** da leitura.
4. Leia 6 nomes e mostre primeiro os nomes de índice **par** (0, 2, 4) e depois os de índice **ímpar** (1, 3, 5).
5. Leia 8 nomes e mostre quantas vezes um nome escolhido por você aparece na lista. Use `.lower()` para ignorar maiúsculas.
6. Leia 8 números inteiros e mostre, para cada elemento, **quantas vezes ele aparece** na lista.

> [!success]- Soluções e dicas
> **1. Ler e mostrar:**
>
> ```python
> numeros = []
> for i in range(6):
>     numeros.append(int(input("Número: ")))
> for numero in numeros:
>     print(numero)
> ```
>
> **2. Lista inversa:**
>
> ```python
> original = []
> for i in range(5):
>     original.append(int(input("Número: ")))
>
> invertida = []
> for i in range(len(original) - 1, -1, -1):
>     invertida.append(original[i])
>
> for i in range(len(original)):
>     print(original[i], invertida[i])
> ```
>
> Existe o método `reverse()`, mas fazer à mão treina índices e laços.
>
> **3.** Use o laço decrescente `for i in range(len(nomes) - 1, -1, -1)` e mostre `nomes[i]`.
>
> **4. Índices pares e ímpares** (o resto da divisão por 2 decide):
>
> ```python
> nomes = []
> for i in range(6):
>     nomes.append(input("Nome: "))
> print("Índices pares:")
> for i in range(len(nomes)):
>     if i % 2 == 0:
>         print(nomes[i])
> print("Índices ímpares:")
> for i in range(len(nomes)):
>     if i % 2 == 1:
>         print(nomes[i])
> ```
>
> **5. Contar um nome:**
>
> ```python
> nomes = []
> for i in range(8):
>     nomes.append(input("Nome: ").lower())
> procurado = input("Nome procurado: ").lower()
> contador = 0
> for nome in nomes:
>     if nome == procurado:
>         contador = contador + 1
> print(procurado, "aparece", contador, "vez(es)")
> ```
>
> Depois confira o resultado com `nomes.count(procurado)`.
>
> **6. Repetições de cada elemento:**
>
> ```python
> numeros = []
> for i in range(8):
>     numeros.append(int(input("Número: ")))
> for numero in numeros:
>     print(numero, "aparece", numeros.count(numero), "vez(es)")
> ```
>
> Um número repetido é mostrado uma vez para cada ocorrência. Como melhorar para mostrar cada valor só uma vez?

### Para fazer em casa

1. Leia letras, uma por vez, até o usuário digitar `#`. Guarde as letras em uma lista e mostre quantas vezes **cada vogal** foi digitada.

> [!success]- Solução
>
> ```python
> letras = []
> letra = input("Letra (# para encerrar): ").lower()
> while letra != "#":
>     letras.append(letra)
>     letra = input("Letra (# para encerrar): ").lower()
> for vogal in ["a", "e", "i", "o", "u"]:
>     print(vogal, ":", letras.count(vogal))
> ```
>
> O `for` pode percorrer uma lista escrita direto no código.

### Desafio (opcional)

> [!tip] Lista que encolhe
> Crie uma lista com 8 números. Some o primeiro com o último, o segundo com o penúltimo, e assim por diante, e guarde as somas em uma lista de 4 elementos. Na lista de 4, **subtraia** o primeiro do último e o segundo do penúltimo, e guarde em uma lista de 2. Na lista de 2, **multiplique** os dois elementos e guarde em uma lista de 1. Mostre as três listas novas. Com a lista `[1, 3, -5, 4, 2, 6, 3, 4]`, o resultado esperado é `[5, 6, 1, 6]`, `[-1, 5]` e `[-5]`.

> [!success]- Solução
> O índice `-1 - i` conta a partir do fim.
>
> ```python
> v1 = [1, 3, -5, 4, 2, 6, 3, 4]
>
> v2 = []
> for i in range(len(v1) // 2):
>     v2.append(v1[i] + v1[-1 - i])
>
> v3 = []
> for i in range(len(v2) // 2):
>     v3.append(v2[i] - v2[-1 - i])
>
> v4 = []
> for i in range(len(v3) // 2):
>     v4.append(v3[i] * v3[-1 - i])
>
> print(v2, v3, v4)
> ```

## Erros comuns

- **`IndexError`**: pedir um índice que não existe (`notas[5]` em uma lista de 5 elementos) ou usar `range(len(lista) + 1)`.
- **Confundir posição e índice**: a 1ª posição é o índice `0`, e a última é `len(lista) - 1`.
- **Criar a lista dentro do laço**: `notas = []` dentro do `for` esvazia a lista a cada volta.
- **`lista = lista.append(x)`**: o `append` não devolve a lista, e a variável vira `None`.
- **Calcular a média de uma lista vazia**: `sum(notas) / len(notas)` com zero elementos divide por zero. Confira se há ao menos um elemento.
- **Misturar `[ ]` e `( )`**: colchetes escolhem um elemento (`notas[2]`), e parênteses chamam uma função (`len(notas)`).
- **Trocar o tipo ao guardar**: guardar o resultado de `input()` sem `float()` ou `int()` coloca **texto** na lista, e `sum` e `max` deixam de funcionar como esperado.

## Para revisar

> [!question] Perguntas
>
> 1. O que é uma lista e para que serve?
> 2. Qual é o índice do primeiro elemento? E do último, em uma lista com 5 elementos?
> 3. Qual a diferença entre `for nota in notas` e `for i in range(len(notas))`?
> 4. Qual o valor de `lista[1]` depois de `lista = [10, 20, 30]` e `lista.append(40)`?
> 5. O que acontece com `notas[5]` em uma lista de 5 elementos?
> 6. Quais índices produz `range(len(lista) - 1, -1, -1)` para uma lista de 4 elementos?
>
> > [!success]- Respostas
> >
> > 1. Uma lista guarda vários valores em ordem, em uma única variável, e cada valor é acessado pelo índice.
> > 2. O primeiro é `0`. O último, em uma lista de 5, é `4` (ou `-1`).
> > 3. O primeiro entrega cada **valor**. O segundo entrega cada **índice**, e permite acessar também outras listas na mesma posição.
> > 4. `20`. O `append` acrescenta o `40` no fim e não muda o índice 1.
> > 5. O Python interrompe o programa com `IndexError: list index out of range`, porque os índices vão de 0 a 4.
> > 6. `3, 2, 1, 0`, do último índice para o primeiro.

## Próxima aula

O boletim já guarda as notas e os nomes. Mas como **encontrar** um aluno pelo nome? E como mostrar as notas **em ordem**, da maior para a menor? Na [[uc1.07 - Pesquisa ordenacao e fechamento do boletim|próxima aula]], vamos aprender a **pesquisar** e **ordenar** listas, e fechar o boletim da turma.
