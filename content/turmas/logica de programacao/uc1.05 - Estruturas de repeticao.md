---
title: uc1.05 - Estruturas de repetição
date: 2026-12-02
draft: false
tags:
  - logica/aulas/uc1
  - python/repeticao
  - senac
description: "Estruturas de repetição em Python: while, for e range, contadores, acumuladores e validação de entrada, aplicados ao boletim da turma."
uc: 1
aula: 5
---

> [!abstract] Resumo da aula
> Nesta aula, o programa aprende a **repetir**. Partimos de um problema novo, o boletim da turma, e descobrimos que escrever o mesmo trecho várias vezes não funciona. Com `while`, `for` e `range`, usamos contadores e acumuladores para processar quantos alunos forem necessários e validamos os dados digitados.

Na [[uc1.04 - Estruturas condicionais e fechamento do caixa|Aula 4]], o caixa da cantina aprendeu a decidir, mas atende **um pedido por vez**. Agora vamos mudar de cenário: a coordenação do curso precisa processar as notas de uma turma inteira.

## O caso do boletim da turma

Ao final de cada módulo, a coordenação recebe a nota de cada aluno e precisa calcular a **média da turma**. Fazer isso à mão consome tempo e gera erros, então a ideia é um programa.

> [!todo] Antes de continuar
> Escreva um programa que leia as notas de **5 alunos** e mostre a média da turma, usando **apenas variáveis** (`nota1`, `nota2` e assim por diante). Depois responda: quantas linhas seriam necessárias para uma turma de **30 alunos**? E se a turma de amanhã tiver um número diferente de alunos?

> [!success]- Resposta
>
> ```python
> nota1 = float(input("Nota do aluno 1: "))
> nota2 = float(input("Nota do aluno 2: "))
> nota3 = float(input("Nota do aluno 3: "))
> nota4 = float(input("Nota do aluno 4: "))
> nota5 = float(input("Nota do aluno 5: "))
> media = (nota1 + nota2 + nota3 + nota4 + nota5) / 5
> print("Média da turma:", media)
> ```
>
> Para 30 alunos, seriam 30 variáveis, 30 leituras e uma soma com 30 termos, mais de 60 linhas. Para uma turma de tamanho diferente, seria preciso **reescrever** o programa. O trecho que lê uma nota é sempre o mesmo, e o que muda é só a quantidade de vezes.

## Estrutura de repetição

> [!info] Estrutura de repetição
> Uma **estrutura de repetição** (ou laço) executa um bloco de comandos várias vezes, sem que seja preciso escrever o bloco várias vezes. Cada execução do bloco é uma **volta**.

Em Python, as duas estruturas de repetição são o `while` ("enquanto") e o `for` ("para").

## `while`: repetir enquanto a condição for verdadeira

O `while` testa uma condição **antes de cada volta**. Se for verdadeira, executa o bloco e testa de novo. Quando a condição fica falsa, o laço termina.

Preveja o que este programa mostra:

```python
contador = 1
while contador <= 5:
    print("Repetição número", contador)
    contador = contador + 1
print("Fim")
```

> [!success]- Resposta
>
> ```text
> Repetição número 1
> Repetição número 2
> Repetição número 3
> Repetição número 4
> Repetição número 5
> Fim
> ```
>
> Quando `contador` chega a 6, a condição `contador <= 5` fica falsa e o laço termina. O `print("Fim")` não tem recuo, então executa uma só vez, depois do laço.

### Contador

> [!info] Contador
> Um **contador** é uma variável com um **valor inicial** que é **incrementada** (aumentada) a cada volta. Ele diz quantas vezes o laço já executou e ajuda a decidir quando parar.

Três momentos no uso do contador:

1. **Iniciar**: `contador = 1`, antes do laço.
2. **Testar**: `while contador <= 5`, a condição de parada.
3. **Incrementar**: `contador = contador + 1`, dentro do bloco.

Em Python, `contador += 1` é uma forma abreviada de escrever `contador = contador + 1`.

> [!warning] Laço infinito
> Se o bloco **não** altera o que a condição testa, ela nunca fica falsa e o programa não termina. É o que acontece quando esquecemos o incremento:
>
> ```python
> # NÃO EXECUTE: laço infinito
> contador = 1
> while contador <= 5:
>     print("Repetição número", contador)
> ```
>
> No Colab, se isso acontecer, clique no botão de **parar** (quadrado) ao lado da célula para interromper a execução. O mesmo problema acontece se o incremento ficar **fora** do bloco, sem o recuo.

### Teste de mesa de um laço

Acompanhe as variáveis a cada volta. Este programa lê 3 notas e soma:

```python
contador = 1
soma = 0
while contador <= 3:
    nota = float(input("Nota: "))
    soma = soma + nota
    contador = contador + 1
media = soma / 3
print("Média:", media)
```

Com as notas `6`, `8` e `7`:

| Momento | contador | nota | soma |
| --- | --- | --- | --- |
| Antes do laço | 1 | | 0 |
| Fim da volta 1 | 2 | 6 | 6 |
| Fim da volta 2 | 3 | 8 | 14 |
| Fim da volta 3 | 4 | 7 | 21 |
| Teste `4 <= 3` | 4 | 7 | 21 |

O último teste é falso, o laço termina e a média é `21 / 3 = 7.0`.

### Acumulador

> [!info] Acumulador
> Um **acumulador** é uma variável que vai **juntando** valores a cada volta, como a `soma` do exemplo. Ele precisa de um valor inicial (`soma = 0`) **antes** do laço.

## Quantidade variável de alunos

Para a turma de qualquer tamanho, o programa pergunta a quantidade e usa esse valor na condição:

```python
quantidade = int(input("Quantos alunos? "))
contador = 1
soma = 0
while contador <= quantidade:
    nota = float(input("Nota do aluno: "))
    soma = soma + nota
    contador = contador + 1
print("Média da turma:", soma / quantidade)
```

### Validar a quantidade

Se o usuário digitar `0` ou um número negativo, o programa divide por zero ou nem entra no laço. Em vez de encerrar, podemos **pedir de novo** até vir um valor válido:

```python
quantidade = int(input("Quantos alunos? "))
while quantidade <= 0:
    print("A quantidade precisa ser maior que zero.")
    quantidade = int(input("Quantos alunos? "))
```

Outra forma muito usada em Python é o `while True` (repete para sempre) com um **`break`**, que interrompe o laço quando o valor é válido:

```python
while True:
    quantidade = int(input("Quantos alunos? "))
    if quantidade > 0:
        break
    print("A quantidade precisa ser maior que zero.")
```

Com `while True`, o bloco executa **pelo menos uma vez**, o que combina com pedir um dado antes de testá-lo.

## `for` e `range`: repetir um número conhecido de vezes

Quando sabemos **quantas** voltas serão, o `for` junta o contador, o teste e o incremento em uma só linha. A função `range` gera os valores:

```python
for contador in range(1, 6):
    print("Repetição número", contador)
```

> [!warning] O `range` não inclui o último valor
> `range(1, 6)` gera `1, 2, 3, 4, 5`. O valor final (`6`) **não** entra. Com um só argumento, `range(5)` gera `0, 1, 2, 3, 4`, ou seja, 5 voltas começando em zero.

Prever antes de rodar:

```python
for i in range(5, 0, -1):
    print(i)
```

```python
for i in range(0, 11, 2):
    print(i)
```

> [!success]- Respostas
> O primeiro conta de forma **decrescente**: `5, 4, 3, 2, 1`. O terceiro argumento de `range` é o **passo**: `-1` desce de um em um. O segundo mostra `0, 2, 4, 6, 8, 10`, subindo de 2 em 2.

A média da turma com `for`:

```python
quantidade = int(input("Quantos alunos? "))
soma = 0
for i in range(quantidade):
    nota = float(input("Nota do aluno: "))
    soma = soma + nota
print("Média da turma:", soma / quantidade)
```

> [!tip] `while` ou `for`?
> Use o `for` quando o número de voltas é **conhecido** antes de começar (5 alunos, de 1 a 10). Use o `while` quando a repetição depende de uma **condição** (até digitar a senha certa, até o usuário digitar `fim`).

## Repetição com decisão

Dentro de um laço, podemos usar o `if`. Para **contar** quantos alunos foram aprovados (nota 7 ou mais), usamos um contador que só aumenta quando a condição é verdadeira:

```python
aprovados = 0
for i in range(5):
    nota = float(input("Nota: "))
    if nota >= 7:
        aprovados = aprovados + 1
print("Aprovados:", aprovados)
```

### Parar por um sinal

Às vezes não sabemos quantos dados virão. Uma saída é combinar com o usuário uma palavra de parada (um **sinal**), como `fim`:

```python
nome = input("Nome (ou fim para encerrar): ")
total = 0
while nome != "fim":
    total = total + 1
    nome = input("Nome (ou fim para encerrar): ")
print("Nomes lidos:", total)
```

O primeiro `input` fica **antes** do laço e o segundo fica **no fim** do bloco. Assim o sinal `fim` nunca é contado como nome.

### Dois jeitos do mesmo problema

Contar quantas vezes os nomes `ana` e `bia` foram digitados em uma lista de N nomes. Veja com `while` e com `for`:

**Com `while`:**

```python
quantidade = int(input("Quantos nomes? "))
contador = 1
qtd_ana = 0
qtd_bia = 0
while contador <= quantidade:
    nome = input("Nome: ").lower()
    if nome == "ana":
        qtd_ana = qtd_ana + 1
    if nome == "bia":
        qtd_bia = qtd_bia + 1
    contador = contador + 1
print("Ana:", qtd_ana, "| Bia:", qtd_bia)
```

**Com `for`:**

```python
quantidade = int(input("Quantos nomes? "))
qtd_ana = 0
qtd_bia = 0
for contador in range(quantidade):
    nome = input("Nome: ").lower()
    if nome == "ana":
        qtd_ana = qtd_ana + 1
    if nome == "bia":
        qtd_bia = qtd_bia + 1
print("Ana:", qtd_ana, "| Bia:", qtd_bia)
```

O `for` dispensa o `contador = 1` e o `contador = contador + 1`, e por isso há menos risco de esquecer o incremento. Repare que o `.lower()` faz `Ana` e `ana` contarem como o mesmo nome. Nomes com acento exigem que o texto seja igual ao digitado, e por isso usamos nomes sem acento.

## Pratique no Colab: o boletim com repetição

Use o notebook da aula no Google Colab ([[Python com Colab]]). Comece pelo nível que preferir e avance quando concluir.

> [!todo] Nível 1: completar o código
>
> ```python
> quantidade = int(input("Quantos alunos? "))
> contador = 1
> soma = 0
> while contador ______ quantidade:
>     nota = float(input("Nota do aluno: "))
>     soma = soma + ______
>     contador = contador + ______
> print("Média da turma:", soma / quantidade)
> ```

> [!success]- Resposta do nível 1
> As lacunas são `<=`, `nota` e `1`.

> [!todo] Nível 2: média de N notas com validação
> Escreva um programa que leia a **quantidade de alunos** (peça de novo se for zero ou negativa) e depois as **notas**, e mostre a média da turma.

> [!success]- Possível solução do nível 2
>
> ```python
> while True:
>     quantidade = int(input("Quantos alunos? "))
>     if quantidade > 0:
>         break
>     print("A quantidade precisa ser maior que zero.")
>
> soma = 0
> for i in range(quantidade):
>     nota = float(input("Nota do aluno: "))
>     soma = soma + nota
> print("Média da turma:", soma / quantidade)
> ```

> [!todo] Nível 3: aprovados e notas válidas
> Acrescente ao programa: a quantidade de **aprovados** (nota 7 ou mais) e a **validação de cada nota** (só vale de 0 a 10; se for inválida, peça de novo a mesma nota).
>
> > [!success] Solução no [Google Colab](https://colab.research.google.com/drive/1TUHE6j7yAAdoyY67ycKJoiKDpEl6y8cJ?usp=sharing)

Depois, **troque de código com um colega** e faça o teste de mesa do programa dele com 3 notas. Procure também algum risco de **laço infinito**.

## Exercícios para treinar

1. Mostre a **tabuada do 7**, de `7 x 1 = 7` até `7 x 10 = 70`.
2. Mostre a tabuada de **qualquer número** lido do usuário.
3. Calcule a **soma dos números ímpares que são múltiplos de 3**, de 1 até 500.
4. Leia um número maior que 1 (peça de novo se não for) e mostre o seu **fatorial**.
5. Leia uma **senha** em até 3 tentativas. Se acertar (`CORRETO`), mostre `OK` e encerre. A cada erro, mostre uma mensagem. Na terceira tentativa errada, mostre `SENHA DIGITADA ERRADAMENTE, TENTATIVAS ESGOTADAS.`
6. Leia N números e some, separadamente, os **positivos** e os **negativos**. Mostre as duas somas e diga qual delas tem o **maior módulo**.

> [!success]- Soluções e dicas
> **1. Tabuada do 7:**
>
> ```python
> for i in range(1, 11):
>     print("7 x", i, "=", 7 * i)
> ```
>
> **2.** Troque o `7` por uma variável lida com `input`.
>
> **3. Ímpares múltiplos de 3** (o resultado é `20667`):
>
> ```python
> soma = 0
> for numero in range(1, 501):
>     if numero % 2 == 1 and numero % 3 == 0:
>         soma = soma + numero
> print("Soma:", soma)
> ```
>
> **4. Fatorial** (para 5, o resultado é `120`; o acumulador do produto começa em **1**, e não em 0):
>
> ```python
> while True:
>     n = int(input("Número maior que 1: "))
>     if n > 1:
>         break
>     print("O número precisa ser maior que 1.")
>
> fatorial = 1
> for i in range(2, n + 1):
>     fatorial = fatorial * i
> print("Fatorial:", fatorial)
> ```
>
> **5. Senha com 3 tentativas:**
>
> ```python
> SENHA = "CORRETO"
> tentativas = 0
> acertou = False
> while tentativas < 3 and not acertou:
>     senha = input("Senha: ")
>     tentativas = tentativas + 1
>     if senha == SENHA:
>         acertou = True
>     elif tentativas < 3:
>         print("Senha incorreta. Tente novamente.")
> if acertou:
>     print("OK")
> else:
>     print("SENHA DIGITADA ERRADAMENTE, TENTATIVAS ESGOTADAS.")
> ```
>
> **6. Positivos e negativos:**
>
> ```python
> quantidade = int(input("Quantos números? "))
> soma_pos = 0
> soma_neg = 0
> for i in range(quantidade):
>     numero = float(input("Número: "))
>     if numero > 0:
>         soma_pos = soma_pos + numero
>     elif numero < 0:
>         soma_neg = soma_neg + numero
> print("Soma dos positivos:", soma_pos)
> print("Soma dos negativos:", soma_neg)
> if soma_pos >= abs(soma_neg):
>     print("A maior soma em módulo é a dos positivos")
> else:
>     print("A maior soma em módulo é a dos negativos")
> ```

### Para fazer em casa

1. Leia N números e mostre o **maior** e o **menor** deles. Dica: comece com o primeiro número lido como maior **e** como menor.
2. Leia a **idade** e a **altura** de N alunos. Mostre a **idade média** dos alunos com menos de 1.70 m e a **altura média** dos alunos com mais de 20 anos. Cuidado: se nenhum aluno atender à condição, não divida por zero.

> [!success]- Soluções
> **7. Maior e menor:**
>
> ```python
> quantidade = int(input("Quantos números? "))
> primeiro = float(input("Número: "))
> maior = primeiro
> menor = primeiro
> for i in range(quantidade - 1):
>     numero = float(input("Número: "))
>     if numero > maior:
>         maior = numero
>     if numero < menor:
>         menor = numero
> print("Maior:", maior, "| Menor:", menor)
> ```
>
> **8. Médias condicionais:**
>
> ```python
> quantidade = int(input("Quantos alunos? "))
> soma_idade_baixos = 0
> qtd_baixos = 0
> soma_altura_maiores = 0
> qtd_maiores = 0
> for i in range(quantidade):
>     idade = int(input("Idade: "))
>     altura = float(input("Altura (m): "))
>     if altura < 1.70:
>         soma_idade_baixos = soma_idade_baixos + idade
>         qtd_baixos = qtd_baixos + 1
>     if idade > 20:
>         soma_altura_maiores = soma_altura_maiores + altura
>         qtd_maiores = qtd_maiores + 1
> if qtd_baixos > 0:
>     print("Idade média (menos de 1.70 m):", round(soma_idade_baixos / qtd_baixos, 1))
> else:
>     print("Nenhum aluno com menos de 1.70 m")
> if qtd_maiores > 0:
>     print("Altura média (mais de 20 anos):", round(soma_altura_maiores / qtd_maiores, 2))
> else:
>     print("Nenhum aluno com mais de 20 anos")
> ```

### Desafio (opcional)

> [!tip] O dado
> Simule o lançamento de um dado até **sair o número 6**. Some todos os números sorteados, **inclusive o 6**, e mostre a soma. Para sortear, use as duas linhas abaixo:
>
> ```python
> import random
> numero = random.randint(1, 6)
> ```

> [!success]- Solução
>
> ```python
> import random
>
> soma = 0
> numero = 0
> while numero != 6:
>     numero = random.randint(1, 6)
>     print("Saiu", numero)
>     soma = soma + numero
> print("Soma dos números:", soma)
> ```

## Erros comuns

- **Laço infinito**: esquecer o incremento do contador ou colocá-lo fora do bloco (sem o recuo).
- **Incrementar duas vezes** o contador na mesma volta: o laço dá metade das voltas e a média sai errada.
- **Contador no valor errado**: começar em `0` com `<=` dá uma volta a mais. Com `range`, lembre que o valor final **não** entra.
- **Esquecer de zerar o acumulador** antes do laço (`soma = 0`). Sem isso, o Python mostra `NameError`. No fatorial, o acumulador começa em `1`, não em `0`.
- **Dividir pela quantidade errada**: a média usa o número de notas lidas, e não o valor do contador depois do laço.
- **Não converter o `input()`** para número antes de somar ou comparar.
- **Confundir o teste de parada** com o de continuação: `while` repete **enquanto** a condição é verdadeira.

## Para revisar

> [!question] Perguntas
>
> 1. Para que serve uma estrutura de repetição?
> 2. Qual a diferença entre um **contador** e um **acumulador**?
> 3. Quantas vezes executa um `for i in range(3, 8)`? Quais valores `i` assume?
> 4. O que mostra `for i in range(10, 0, -2): print(i)`?
> 5. Quando é melhor usar `for` e quando é melhor usar `while`?
> 6. Para que serve o `break` em um `while True`?
>
> > [!success]- Respostas
> >
> > 1. Para executar um trecho várias vezes sem escrevê-lo várias vezes.
> > 2. O contador **conta** as voltas, aumentando sempre de um valor fixo. O acumulador **junta** valores diferentes (uma soma ou um produto).
> > 3. Executa 5 vezes, e `i` assume `3, 4, 5, 6, 7`.
> > 4. Mostra `10, 8, 6, 4, 2`, um por linha.
> > 5. `for` quando o número de voltas é conhecido. `while` quando a repetição depende de uma condição, como uma senha certa ou uma palavra de parada.
> > 6. Para interromper o laço quando uma condição é atendida, por exemplo quando o valor digitado é válido.

## Próxima aula

Até agora o programa **somou** as notas e as descartou, uma a uma. E se quisermos saber **quais** alunos ficaram acima da média da turma? Para isso é preciso **guardar** todas as notas. Na [[uc1.06 - Listas com repeticao|próxima aula]], vamos aprender as **listas**, que guardam vários valores em uma só variável e combinam com os laços que vimos hoje.
