---
title: "uc1.08 - Funções: procedimentos, parâmetros e retorno"
date: 2026-12-09
draft: false
tags:
  - logica/aulas/uc1
  - python/funcoes
  - senac
description: "Funções em Python: def, parâmetros, retorno e a diferença entre procedimento e função, refatorando o boletim para mudar uma regra em um só lugar."
uc: 1
aula: 8
---

> [!abstract] Resumo da aula
> Nesta aula, o código passa a ser dividido em **partes com nome**: as funções. Partimos de um boletim que repete as mesmas contas em vários lugares, aprendemos a criar funções com `def`, a passar **parâmetros** e a devolver resultados com `return`, e refatoramos o boletim para que uma regra mude em **um só lugar**. Começa aqui uma nova etapa do curso: construir programas maiores, em partes.

Na [[uc1.07 - Pesquisa ordenacao e fechamento do boletim|Aula 7]], o boletim passou a guardar, pesquisar e ordenar as notas. Ele funciona, mas o código foi crescendo e as mesmas contas aparecem em vários lugares. Vamos ver o problema que isso causa.

## O caso: o boletim cresceu

Este programa mostra a situação de cada aluno, conta os aprovados e lista quem está em recuperação. Cada aluno tem duas provas:

```python
nomes = ["Ana", "Bia", "Caio"]
prova1 = [7.0, 5.0, 9.0]
prova2 = [8.0, 6.0, 4.0]

# 1. situação de cada aluno
for i in range(len(nomes)):
    media = (prova1[i] + prova2[i]) / 2
    if media >= 7:
        print(nomes[i], media, "Aprovado")
    elif media >= 5:
        print(nomes[i], media, "Recuperação")
    else:
        print(nomes[i], media, "Reprovado")

# 2. quantidade de aprovados
aprovados = 0
for i in range(len(nomes)):
    media = (prova1[i] + prova2[i]) / 2
    if media >= 7:
        aprovados = aprovados + 1
print("Aprovados:", aprovados)

# 3. quem está em recuperação
for i in range(len(nomes)):
    media = (prova1[i] + prova2[i]) / 2
    if media >= 5 and media < 7:
        print(nomes[i], "está em recuperação")
```

> [!todo] Antes de continuar
> A coordenação mudou a regra: a **média agora é ponderada**, e a prova 2 vale **peso 2**. A média passa a ser `(prova1 + 2 * prova2) / 3`. Altere o programa. Quantos lugares precisaram mudar? O que acontece se você esquecer um deles?

> [!success]- Resposta
> A conta da média aparece em **três** lugares, e os três precisam mudar. Se um for esquecido, o programa fica **contraditório**: uma parte calcula a média de um jeito e outra de outro, e o mesmo aluno pode aparecer como aprovado em um relatório e em recuperação em outro. Em um programa com dezenas de trechos, essa busca fica insustentável. Com a nova regra, as médias passam a ser `7.67`, `5.67` e `5.67`.

A saída é repetir **uma vez** o que é igual e dar um **nome** a esse trecho. Isso é uma **função**.

## Funções

> [!info] Função
> Uma **função** é um trecho de código com um **nome**, que escrevemos **uma vez** e usamos (**chamamos**) quantas vezes for preciso. Dividir um programa em funções é a **modularização**: cada parte cuida de uma tarefa.

Você já usa funções prontas: `print`, `input`, `len`, `sum`, `round`. Agora vamos criar as nossas, com a palavra `def`:

```python
def mostrar_boas_vindas():
    print("Bem-vindo ao boletim da turma")

mostrar_boas_vindas()
mostrar_boas_vindas()
```

Saída:

```text
Bem-vindo ao boletim da turma
Bem-vindo ao boletim da turma
```

- A **definição** começa com `def`, o nome da função, parênteses e dois-pontos. As linhas do corpo ficam recuadas.
- **Definir** a função **não executa** nada. O código só roda quando a função é **chamada**, escrevendo o nome com parênteses.
- Escolha nomes que digam o que a função faz, de preferência com um verbo: `calcular_media`, `mostrar_resultado`.

> [!warning] Defina antes de chamar
> O Python lê o programa de cima para baixo. Se chamar `mostrar_boas_vindas()` **antes** do `def`, ele mostra `NameError: name 'mostrar_boas_vindas' is not defined`.

## Parâmetros

Uma função fica mais útil quando recebe **valores** para trabalhar. Esses valores são os **parâmetros**, escritos entre os parênteses da definição:

```python
def mostrar_situacao(nome, media):
    if media >= 7:
        print(nome, media, "Aprovado")
    else:
        print(nome, media, "Reprovado")

mostrar_situacao("Ana", 7.5)
mostrar_situacao("Bia", 5.5)
```

Saída:

```text
Ana 7.5 Aprovado
Bia 5.5 Reprovado
```

> [!info] Parâmetro e argumento
> O **parâmetro** é a variável que aparece na **definição** (`nome` e `media`). O **argumento** é o valor que passamos na **chamada** (`"Ana"` e `7.5`). Os argumentos entram nos parâmetros **na ordem** em que são escritos.

Se faltar um argumento, o Python interrompe o programa com `TypeError`, avisando que falta um argumento obrigatório: `mostrar_situacao("Ana")` não informa a média.

## Retorno

A função `mostrar_situacao` **mostra** um resultado na tela. Mas muitas vezes queremos que a função **devolva** um valor, para o resto do programa usar. Para isso existe o `return`:

```python
def calcular_media(nota1, nota2):
    return (nota1 + nota2) / 2

media = calcular_media(7.0, 8.0)
print(media)
```

A chamada `calcular_media(7.0, 8.0)` é **substituída pelo valor devolvido** (`7.5`), que pode ser guardado em uma variável, impresso ou usado em outra conta.

> [!info] Procedimento e função com retorno
> Uma função que apenas **executa ações** (como mostrar algo na tela) e não devolve valor é chamada de **procedimento**. Uma função que **devolve um valor** com `return` é uma função com retorno. Em Python, as duas se escrevem com `def`.

> [!warning] `print` não é `return`
> O `print` **mostra** o valor na tela, e o programa não consegue mais usá-lo. O `return` **devolve** o valor para quem chamou a função. Compare:
>
> ```python
> def dobro_com_return(n):
>     return n * 2
>
> def dobro_com_print(n):
>     print(n * 2)
>
> print(dobro_com_return(5) + 1)
> resultado = dobro_com_print(5)
> print(resultado)
> ```
>
> Saída: `11`, depois `10` (do `print` dentro da função) e depois `None`. Uma função sem `return` devolve `None`, que significa "nada". Por isso, `resultado + 1` daria erro.

O `return` também **encerra** a função: o que vem depois dele no mesmo caminho não executa.

> [!warning] Variáveis de dentro ficam dentro
> Uma variável criada dentro da função **só existe lá dentro**:
>
> ```python
> def somar(a, b):
>     resultado_interno = a + b
>
> somar(2, 3)
> print(resultado_interno)
> ```
>
> O `print` mostra `NameError: name 'resultado_interno' is not defined`. Para levar o valor para fora, use `return`.

## O boletim com funções

Agora a refatoração: cada tarefa vira uma função. A conta da média, a regra da situação e a exibição ficam cada uma em um lugar:

```python
def calcular_media(nota1, nota2):
    return (nota1 + nota2) / 2

def situacao(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

def mostrar_resultado(nome, media):
    print(nome, "-", round(media, 2), "-", situacao(media))

nomes = ["Ana", "Bia", "Caio"]
prova1 = [7.0, 5.0, 9.0]
prova2 = [8.0, 6.0, 4.0]

for i in range(len(nomes)):
    media = calcular_media(prova1[i], prova2[i])
    mostrar_resultado(nomes[i], media)
```

Saída:

```text
Ana - 7.5 - Aprovado
Bia - 5.5 - Recuperação
Caio - 6.5 - Recuperação
```

Repare que `mostrar_resultado` **chama** a função `situacao`: uma função pode usar outra.

Agora a nova regra, a média ponderada, muda em **um só lugar**: o `return` de `calcular_media`.

```python
def calcular_media(nota1, nota2):
    return (nota1 + 2 * nota2) / 3
```

O resto do programa não precisa de nenhuma alteração. A saída passa a ser `Ana - 7.67 - Aprovado`, `Bia - 5.67 - Recuperação` e `Caio - 5.67 - Recuperação`.

### Testar uma função isolada

Como a função faz uma tarefa só, podemos **testá-la sozinha**, com casos escolhidos por nós, antes de usá-la no programa:

```python
print(calcular_media(7.0, 8.0))
print(calcular_media(0, 10))
print(calcular_media(10, 10))
```

Com a primeira versão da média (simples), a saída é `7.5`, `5.0` e `10.0`. Compare cada resultado com o que você esperava **antes** de rodar.

> [!tip] Uma função, uma tarefa
> Uma boa função faz **uma** coisa e tem um nome que diz qual é. Crie uma função quando um trecho se **repete**, quando uma tarefa merece um **nome claro** ou quando você quer **testar** uma parte separada do resto.

## Pratique no Colab: funções

Use o notebook da aula no Google Colab ([[Python com Colab]]). Comece pelo nível que preferir.

> [!todo] Nível 1: completar as funções
>
> ```python
> def calcular_media(nota1, nota2):
>     ______ (nota1 + nota2) / 2
>
> def situacao(media):
>     if media >= 7:
>         ______ "Aprovado"
>     elif media >= 5:
>         ______ "Recuperação"
>     else:
>         ______ "Reprovado"
>
> media = calcular_media(6.0, 7.0)
> print(situacao(______))
> ```

> [!success]- Resposta do nível 1
> As quatro primeiras lacunas são `return`, e a última é `media`. O programa mostra `Recuperação`, porque a média de 6.0 e 7.0 é 6.5.

> [!todo] Nível 2: o caixa da cantina em funções
> Reescreva o caixa da aula 4 com três funções: `calcular_total(preco, quantidade)`, `aplicar_desconto(total)` (10% quando o total passa de R\$ 50,00) e `calcular_troco(pago, total)`. No programa principal, use as três para o pedido D (4 almoços a R\$ 18,90, pagos com R\$ 100,00). Teste cada função com 3 casos.

> [!success]- Possível solução do nível 2
>
> ```python
> TAXA_DESCONTO = 0.10
> LIMITE_DESCONTO = 50
>
> def calcular_total(preco, quantidade):
>     return preco * quantidade
>
> def aplicar_desconto(total):
>     if total > LIMITE_DESCONTO:
>         return total - total * TAXA_DESCONTO
>     return total
>
> def calcular_troco(pago, total):
>     return pago - total
>
> total = aplicar_desconto(calcular_total(18.90, 4))
> print("Total:", round(total, 2))
> print("Troco:", round(calcular_troco(100, total), 2))
> ```
>
> A saída é `Total: 68.04` e `Troco: 31.96`. Em `aplicar_desconto`, quando a condição é verdadeira, o `return` de dentro do `if` encerra a função, e o segundo `return` só executa nos outros casos.

> [!todo] Nível 3: funções com listas
> Crie `media_da_lista(notas)`, `maior_nota(notas)` (sem usar `max`) e `contar_aprovados(notas)` (nota 7 ou mais). Teste cada uma com 3 listas, incluindo uma lista de **um só elemento**.

> [!success]- Possível solução do nível 3
>
> ```python
> def media_da_lista(notas):
>     return sum(notas) / len(notas)
>
> def maior_nota(notas):
>     maior = notas[0]
>     for nota in notas:
>         if nota > maior:
>             maior = nota
>     return maior
>
> def contar_aprovados(notas):
>     contador = 0
>     for nota in notas:
>         if nota >= 7:
>             contador = contador + 1
>     return contador
>
> print(media_da_lista([7.0, 8.0, 6.0]))
> print(maior_nota([7.0, 8.0, 6.0]))
> print(contar_aprovados([7.0, 8.0, 6.0]))
> ```
>
> A saída é `7.0`, `8.0` e `2`.
>
> > [!success] Solução no [Google Colab](https://colab.research.google.com/drive/1kLz3B1id_z6niaGvmzbPStRNIg5RSBlo?usp=sharing)

## Exercícios para treinar

Transforme em **funções com retorno** programas que você já escreveu. Em cada uma, teste com pelo menos 3 casos antes de usar.

1. `eh_par(n)`: devolve `True` se `n` é par e `False` se é ímpar.
2. `fatorial(n)`: devolve o fatorial de `n`.
3. `bissexto(ano)`: devolve `True` se o ano é bissexto.
4. `hipotenusa(a, b)`: devolve a hipotenusa de um triângulo retângulo com catetos `a` e `b`.
5. `volume_esfera(raio)`: devolve o volume da esfera arredondado em 2 casas. Se o raio for zero ou negativo, devolve `None`. Use a constante `PI = 3.14159`.
6. `faixa_etaria(idade)`: devolve `"INFANTIL"` (0 a 10), `"JOVEM"` (11 a 17), `"ADULTO"` (acima de 17) ou `"Idade inválida"` (menor que 0 ou maior que 120).

> [!success]- Soluções e conferências
> **1. `eh_par`** (`eh_par(4)` dá `True` e `eh_par(7)` dá `False`):
>
> ```python
> def eh_par(n):
>     return n % 2 == 0
> ```
>
> **2. `fatorial`** (`fatorial(5)` dá `120`; `fatorial(0)` e `fatorial(1)` dão `1`):
>
> ```python
> def fatorial(n):
>     resultado = 1
>     for i in range(2, n + 1):
>         resultado = resultado * i
>     return resultado
> ```
>
> **3. `bissexto`** (2024 e 2000 dão `True`; 1900 e 2023 dão `False`):
>
> ```python
> def bissexto(ano):
>     return (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0
> ```
>
> **4. `hipotenusa`** (`hipotenusa(3, 4)` dá `5.0`):
>
> ```python
> def hipotenusa(a, b):
>     return (a ** 2 + b ** 2) ** 0.5
> ```
>
> **5. `volume_esfera`** (`volume_esfera(3)` dá `113.1`; `volume_esfera(-2)` dá `None`):
>
> ```python
> PI = 3.14159
>
> def volume_esfera(raio):
>     if raio <= 0:
>         return None
>     return round(4 / 3 * PI * raio ** 3, 2)
> ```
>
> **6. `faixa_etaria`** (a validação vem primeiro):
>
> ```python
> def faixa_etaria(idade):
>     if idade < 0 or idade > 120:
>         return "Idade inválida"
>     elif idade <= 10:
>         return "INFANTIL"
>     elif idade <= 17:
>         return "JOVEM"
>     else:
>         return "ADULTO"
> ```

### Para fazer em casa

1. Transforme a **pesquisa sequencial** da aula 7 na função `buscar(lista, procurado)`, que devolve o índice da primeira ocorrência, ou `-1`.
2. Transforme a **pesquisa binária** na função `buscar_binaria(lista_ordenada, procurado)`, com o mesmo tipo de retorno.

> [!success]- Soluções
> **7. `buscar`:**
>
> ```python
> def buscar(lista, procurado):
>     for i in range(len(lista)):
>         if lista[i] == procurado:
>             return i
>     return -1
>
> print(buscar(["Ana", "Bia", "Caio"], "Bia"))
> print(buscar(["Ana", "Bia", "Caio"], "Zeca"))
> ```
>
> A saída é `1` e `-1`. O `return` dentro do laço **encerra** a função assim que o valor é achado, sem precisar de `break`.
>
> **8. `buscar_binaria`:**
>
> ```python
> def buscar_binaria(lista_ordenada, procurado):
>     inicio = 0
>     fim = len(lista_ordenada) - 1
>     while inicio <= fim:
>         meio = (inicio + fim) // 2
>         if lista_ordenada[meio] == procurado:
>             return meio
>         elif procurado < lista_ordenada[meio]:
>             fim = meio - 1
>         else:
>             inicio = meio + 1
>     return -1
>
> numeros = [3, 8, 12, 15, 21, 27, 30, 41, 56]
> print(buscar_binaria(numeros, 27))
> print(buscar_binaria(numeros, 10))
> ```
>
> A saída é `5` e `-1`.

## Erros comuns

- **Definir e não chamar**: escrever o `def` e esperar que a função execute. Sem a chamada, nada acontece.
- **Chamar antes de definir**: o Python lê de cima para baixo e mostra `NameError`.
- **Esquecer o `return`**: a função devolve `None` e a conta seguinte dá erro ou resultado estranho.
- **Usar `print` no lugar de `return`**: o valor aparece na tela, mas o programa não consegue usá-lo.
- **Argumentos na ordem errada ou em quantidade errada**: `calcular_troco(total, pago)` troca os valores e `calcular_media(7.0)` dá `TypeError`.
- **Esquecer os parênteses na chamada**: `calcular_media` sozinho é a **função**, e não o seu resultado. O `print` mostra algo como `<function calcular_media at ...>`.
- **Usar fora uma variável que só existe dentro da função**, causando `NameError`.
- **Fazer demais na mesma função**: uma função que lê, calcula e imprime é difícil de testar. Separe as tarefas.

## Para revisar

> [!question] Perguntas
>
> 1. Para que servem as funções?
> 2. Qual a diferença entre parâmetro e argumento?
> 3. Qual a diferença entre `print` e `return`?
> 4. O que uma função devolve quando não tem `return`?
> 5. Por que, no boletim com funções, a regra da média mudou em um só lugar?
> 6. O que acontece se chamar uma função antes de defini-la?
>
> > [!success]- Respostas
> >
> > 1. Para dar um nome a um trecho de código, escrevê-lo uma vez e usá-lo quantas vezes for preciso, deixando o programa dividido em tarefas e mais fácil de testar e de alterar.
> > 2. O parâmetro é a variável da **definição** (`def somar(a, b)`). O argumento é o valor da **chamada** (`somar(2, 3)`).
> > 3. `print` mostra um valor na tela. `return` devolve o valor ao programa, que pode guardá-lo ou usá-lo em outra conta.
> > 4. `None`, que significa "nada".
> > 5. Porque a conta da média está escrita só dentro de `calcular_media`, e todos os outros trechos chamam essa função em vez de repetir a conta.
> > 6. O Python lê de cima para baixo e mostra `NameError`, porque o nome ainda não existe.

## Próxima aula

Agora você sabe criar funções com parâmetros e retorno. Na [[uc1.09 - Praticando funcoes selecao repeticao e listas combinadas|próxima aula]], vamos **praticar**: resolver problemas que combinam funções com `if`, laços e listas, em grupos, e melhorar o código uns dos outros. Isso prepara a construção do mini-banco, o grande projeto das próximas aulas.
