---
title: "uc1.12 - Matrizes e tabelas: extrato de transações"
date: 2026-12-15
draft: false
tags:
  - logica/aulas/uc1
  - python/matrizes
  - mini-banco
  - senac
description: "Matrizes em Python: listas de listas, laços aninhados e tabelas, aplicados às notas da turma e ao extrato de transações do mini-banco."
uc: 1
aula: 12
---

> [!abstract] Resumo da aula
> Nesta aula, o mini-banco ganha o **extrato**. Aprendemos a **matriz**, uma tabela com linhas e colunas feita de listas dentro de listas, a percorrê-la com **laços aninhados** e a fazer contas por linha, por coluna e no total. Depois usamos a matriz para emitir o extrato de uma conta e para calcular o total de depósitos e de saques.

Na [[uc1.11 - Registros com dicionarios criando contas|Aula 11]], as contas passaram a ser registros guardados em arquivo. Um banco também precisa mostrar o **extrato**: a tabela das movimentações de uma conta.

## O problema: guardar uma tabela

> [!todo] Em duplas, no papel
> Desenhe o **extrato** de uma conta, com as colunas **data**, **tipo** (depósito, saque ou recusada), **valor** e **saldo**, e pelo menos 5 linhas. Depois decida: **como guardar essa tabela em Python?** Quantas variáveis, listas ou dicionários você usaria?

> [!success]- Conversa de fechamento
> Uma tabela tem **linhas** (cada movimentação) e **colunas** (cada dado). Uma ideia é uma lista em que cada elemento é **uma linha**, e cada linha é uma **lista** com os valores das colunas:
>
> ```python
> extrato = [
>     ["01/12", "Depósito", 100.0, 150.0],
>     ["02/12", "Saque", 30.0, 120.0],
> ]
> ```
>
> Isso é uma **matriz**. Outra ideia, que também funciona, é uma lista de dicionários, um por linha, como na aula 11. Vamos aprender a matriz e depois comparar.

## Matriz

> [!info] Matriz
> Uma **matriz** é uma tabela de valores organizada em **linhas** e **colunas**. Em Python, é uma **lista de listas**: a lista externa guarda as linhas, e cada linha é uma lista com os valores das colunas.

Três alunos com quatro notas cada formam uma matriz de **3 linhas** e **4 colunas**:

```python
notas = [
    [7.0, 8.0, 6.5, 9.0],
    [5.5, 6.0, 7.0, 4.0],
    [9.0, 9.5, 8.0, 10.0],
]
```

Para acessar um valor, usamos **dois índices**: `notas[linha][coluna]`. Os dois começam em 0.

| | coluna 0 | coluna 1 | coluna 2 | coluna 3 |
| --- | --- | --- | --- | --- |
| **linha 0** | 7.0 | 8.0 | 6.5 | 9.0 |
| **linha 1** | 5.5 | 6.0 | 7.0 | 4.0 |
| **linha 2** | 9.0 | 9.5 | 8.0 | 10.0 |

Preveja antes de rodar:

```python
print(notas[0][0])
print(notas[1][2])
print(notas[2][-1])
print(len(notas))
print(len(notas[0]))
```

> [!success]- Resposta
> Mostra `7.0`, `7.0`, `10.0`, `3` e `4`, um por linha. `notas[1]` é a segunda linha, e `[2]` é a terceira coluna dela. `len(notas)` é a quantidade de **linhas**, e `len(notas[0])` é a quantidade de **colunas**.

Para alterar um valor: `notas[1][3] = 5.0`. Pedir uma linha ou coluna que não existe (`notas[3][0]` ou `notas[0][4]`) causa `IndexError`.

## Percorrer uma matriz: laços aninhados

Para passar por **todos** os valores, usamos **um laço dentro de outro**: o de fora percorre as linhas, e o de dentro percorre as colunas de cada linha. A cada volta do laço de fora, o de dentro executa por completo.

```python
for linha in notas:
    for nota in linha:
        print(nota, end=" ")
    print()
```

O `end=" "` troca a quebra de linha do `print` por um espaço, para os valores de uma linha ficarem lado a lado. O `print()` sozinho, no fim da linha, pula para a linha seguinte. A saída reproduz a tabela:

```text
7.0 8.0 6.5 9.0 
5.5 6.0 7.0 4.0 
9.0 9.5 8.0 10.0 
```

Quando precisamos dos **índices**, percorremos com `range`:

```python
for i in range(len(notas)):
    for j in range(len(notas[i])):
        print("Aluno", i + 1, "prova", j + 1, ":", notas[i][j])
```

### Média de cada aluno (por linha)

```python
for i in range(len(notas)):
    soma = 0
    for nota in notas[i]:
        soma = soma + nota
    print("Aluno", i + 1, "média", round(soma / len(notas[i]), 1))
```

Saída: `Aluno 1 média 7.6`, `Aluno 2 média 5.6` e `Aluno 3 média 9.1`.

> [!warning] Zere o acumulador no lugar certo
> O `soma = 0` está **dentro** do laço de fora, para recomeçar a cada aluno. Se ficar **antes** dele, a soma continua acumulando as notas do aluno anterior, e as médias saem erradas.

### Média de cada prova (por coluna)

Para percorrer por **coluna**, invertemos os laços: o de fora passa pelas colunas, e o de dentro pelas linhas.

```python
for j in range(len(notas[0])):
    soma = 0
    for i in range(len(notas)):
        soma = soma + notas[i][j]
    print("Prova", j + 1, "média", round(soma / len(notas), 1))
```

Saída: `Prova 1 média 7.2`, `Prova 2 média 7.8`, `Prova 3 média 7.2` e `Prova 4 média 7.7`.

### Média geral

```python
total = 0
quantidade = 0
for linha in notas:
    for nota in linha:
        total = total + nota
        quantidade = quantidade + 1
print("Média geral:", round(total / quantidade, 1))
```

Saída: `Média geral: 7.5`.

## Montar uma matriz com repetição

Para ler uma matriz do usuário, o laço de fora monta **cada linha** (uma lista nova) e o de dentro lê os valores dela:

```python
alunos = int(input("Quantos alunos? "))
provas = int(input("Quantas provas? "))
notas = []
for i in range(alunos):
    linha = []
    for j in range(provas):
        linha.append(float(input("Nota do aluno " + str(i + 1) + ", prova " + str(j + 1) + ": ")))
    notas.append(linha)
print(notas)
```

> [!warning] As linhas não podem ser a mesma lista
> Criar uma matriz com `[[0, 0, 0]] * 2` parece prático, mas repete a **mesma** lista duas vezes (lembre do `b = a` da aula 11):
>
> ```python
> errada = [[0, 0, 0]] * 2
> errada[0][0] = 5
> print(errada)
> ```
>
> A saída é `[[5, 0, 0], [5, 0, 0]]`: mudar a primeira linha mudou as duas. Para criar linhas **independentes**, use um laço que acrescenta uma lista nova a cada volta, como no código acima.

## O extrato como matriz

Cada **linha** do extrato é um movimento, e as **colunas** são a data, o tipo, o valor e o saldo depois do movimento. Veja o resultado esperado para a conta com saldo inicial `50` e as transações abaixo (a regra de aceitar ou recusar é a `pode_aplicar` da aula 10):

| Data | Valor da transação |
| --- | --- |
| 01/12 | `100.0` |
| 02/12 | `-30.0` |
| 03/12 | `-500.0` |
| 04/12 | `0.0` |
| 05/12 | `50.0` |

O extrato, em forma de matriz, fica assim:

```python
[
    ["01/12", "Depósito", 100.0, 150.0],
    ["02/12", "Saque", 30.0, 120.0],
    ["03/12", "Recusada", 500.0, 120.0],
    ["04/12", "Recusada", 0.0, 120.0],
    ["05/12", "Depósito", 50.0, 170.0],
]
```

Repare que as transações recusadas **entram** no extrato, com o tipo `Recusada` e sem alterar o saldo, e que o valor do saque aparece **sem sinal**. Impresso como tabela, o extrato deve ficar parecido com isto:

```text
Data     Tipo       Valor      Saldo
01/12    Depósito   100.0      150.0
02/12    Saque      30.0       120.0
03/12    Recusada   500.0      120.0
04/12    Recusada   0.0        120.0
05/12    Depósito   50.0       170.0
```

E os totais: **depósitos** `150.0`, **saques** `30.0` e **2** transações recusadas.

> [!info] Alinhar colunas
> O método `texto.ljust(n)` completa o texto com espaços à direita até ter `n` caracteres. Usado em cada coluna, deixa a tabela alinhada: `"Saque".ljust(10)`.

### Matriz ou lista de dicionários?

Os dois jeitos de guardar o extrato funcionam. Compare como se lê o saldo de uma linha:

```python
saldo_com_matriz = linha[3]
saldo_com_dicionario = movimento["saldo"]
```

| | Matriz | Lista de dicionários |
| --- | --- | --- |
| Acesso | por **posição** (`linha[3]`): é preciso lembrar a ordem das colunas | por **nome** (`movimento["saldo"]`): o código se explica |
| Bom para | tabelas numéricas e grades, onde todas as células têm o mesmo sentido | registros com campos de tipos e papéis diferentes |

Aqui usamos a matriz para treinar. Em um sistema maior, um dicionário por movimento deixaria o código mais legível.

## Pratique no Colab: o extrato do mini-banco

Use o notebook da aula no Google Colab ([[Python com Colab]]). Para mais sobre matrizes, veja [[Matriz]]. Em grupos, comece pelo nível que preferir.

> [!todo] Nível 1: completar a média por linha
>
> ```python
> notas = [[7.0, 8.0], [5.0, 6.0], [9.0, 10.0]]
> for i in range(len(notas)):
>     soma = 0
>     for j in range(len(______)):
>         soma = soma + notas[i][______]
>     print("Aluno", i + 1, "média:", soma / len(notas[i]))
> ```

> [!success]- Resposta do nível 1
> As lacunas são `notas[i]` e `j`. A saída é `Aluno 1 média: 7.5`, `Aluno 2 média: 5.5` e `Aluno 3 média: 9.5`.

> [!todo] Nível 2: o extrato
> Escreva as funções:
>
> - `gerar_extrato(saldo_inicial, transacoes)`: recebe o saldo inicial e uma lista de transações no formato `[data, valor]` e devolve a **matriz** do extrato, como no exemplo acima;
> - `mostrar_extrato(extrato)`: imprime a matriz como tabela, com cabeçalho;
> - `total_por_tipo(extrato, tipo)`: soma os valores das linhas de um tipo;
> - `contar_tipo(extrato, tipo)`: conta as linhas de um tipo.
>
> Teste com as transações do exemplo, e confira os totais.

> [!success]- Possível solução do nível 2
>
> ```python
> def pode_aplicar(saldo, valor):
>     # regra da aula 10
>     if valor == 0:
>         return False
>     if valor < 0 and abs(valor) > saldo:
>         return False
>     return True
>
> def gerar_extrato(saldo_inicial, transacoes):
>     saldo = float(saldo_inicial)
>     extrato = []
>     for transacao in transacoes:
>         data = transacao[0]
>         valor = transacao[1]
>         if pode_aplicar(saldo, valor):
>             saldo = saldo + valor
>             if valor > 0:
>                 tipo = "Depósito"
>             else:
>                 tipo = "Saque"
>         else:
>             tipo = "Recusada"
>         extrato.append([data, tipo, abs(valor), saldo])
>     return extrato
>
> def mostrar_extrato(extrato):
>     print("Data".ljust(8), "Tipo".ljust(10), "Valor".ljust(10), "Saldo")
>     for linha in extrato:
>         print(linha[0].ljust(8), linha[1].ljust(10), str(linha[2]).ljust(10), linha[3])
>
> def total_por_tipo(extrato, tipo):
>     total = 0
>     for linha in extrato:
>         if linha[1] == tipo:
>             total = total + linha[2]
>     return total
>
> def contar_tipo(extrato, tipo):
>     contador = 0
>     for linha in extrato:
>         if linha[1] == tipo:
>             contador = contador + 1
>     return contador
>
> transacoes = [["01/12", 100.0], ["02/12", -30.0], ["03/12", -500.0], ["04/12", 0.0], ["05/12", 50.0]]
> extrato = gerar_extrato(50, transacoes)
> mostrar_extrato(extrato)
> print("Depósitos:", total_por_tipo(extrato, "Depósito"))
> print("Saques:", total_por_tipo(extrato, "Saque"))
> print("Recusadas:", contar_tipo(extrato, "Recusada"))
> ```
>
> A saída mostra a tabela do exemplo, seguida de `Depósitos: 150.0`, `Saques: 30.0` e `Recusadas: 2`.

> [!todo] Nível 3: integrar ao mini-banco
> Guarde o extrato **dentro de cada conta**, em um campo `"extrato"`, e acrescente ao menu do mini-banco a opção **5. Extrato**, que mostra a tabela e os totais de depósitos e de saques da conta escolhida. A cada transação aplicada **ou recusada**, uma linha nova entra no extrato.

> [!success]- Dica para o nível 3
> Em `criar_conta`, acrescente `"extrato": []` ao dicionário. Troque `aplicar_transacao` por esta versão, que também recebe a data:
>
> ```python
> def aplicar_transacao(conta, valor, data):
>     if valor > 0:
>         tipo = "Depósito"
>     else:
>         tipo = "Saque"
>     aceita = pode_aplicar(conta["saldo"], valor)
>     if aceita:
>         conta["saldo"] = conta["saldo"] + valor
>     else:
>         tipo = "Recusada"
>     conta["extrato"].append([data, tipo, abs(valor), conta["saldo"]])
>     return aceita
> ```
>
> Na opção 4 do menu, peça a data com `input` e a passe à função. A nova opção 5 do menu:
>
> ```python
>     elif opcao == "5":
>         numero = int(input("Número da conta: "))
>         conta = buscar_conta(contas, numero)
>         if conta is None:
>             print("Conta não encontrada.")
>         else:
>             mostrar_extrato(conta["extrato"])
>             print("Depósitos:", total_por_tipo(conta["extrato"], "Depósito"))
>             print("Saques:", total_por_tipo(conta["extrato"], "Saque"))
> ```
>
> Atenção: o arquivo de texto da aula 11 guarda só número, titular e saldo. O extrato não é gravado nele, e guardá-lo exigiria outro formato, o que fica como desafio.

### O que o mini-banco precisa ter ao final

Guarde o código do seu grupo: ele será **testado e revisado por outro grupo** na aula 15. A versão de entrega deve ter:

- funções para **depósito, saque e saldo**, com a regra de aceitar e recusar (aula 10);
- **contas como registros** (dicionários), com cadastro, busca e listagem (aula 11);
- as contas gravadas em **arquivo** (aula 11);
- o **extrato** em forma de matriz, com os totais (hoje);
- a **tabela de casos de teste** com o esperado e o obtido de cada caso.

## Exercícios para treinar

1. **Notas da turma.** Leia a quantidade de alunos e de provas, monte a matriz de notas e mostre a **média de cada aluno** e a **média geral** da turma.
2. **Maior nota.** Em uma matriz de notas, mostre a **maior nota** e a **posição** dela (aluno e prova).
3. **Diagonal.** Dada a matriz `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]`, calcule a **soma da diagonal principal** (os valores em que a linha e a coluna têm o mesmo índice).
4. **Tabuada em tabela.** Monte uma matriz 5 por 5 em que cada célula é o produto da sua linha pela sua coluna (começando em 1) e imprima como tabela.
5. **Filtrar o extrato.** Escreva `filtrar_por_tipo(extrato, tipo)`, que devolve uma **nova matriz** só com as linhas de um tipo. Use o extrato do exemplo.

> [!success]- Soluções
> **1. Notas da turma:**
>
> ```python
> alunos = int(input("Quantos alunos? "))
> provas = int(input("Quantas provas? "))
> notas = []
> for i in range(alunos):
>     linha = []
>     for j in range(provas):
>         linha.append(float(input("Nota: ")))
>     notas.append(linha)
>
> total = 0
> for i in range(alunos):
>     soma = 0
>     for nota in notas[i]:
>         soma = soma + nota
>         total = total + nota
>     print("Aluno", i + 1, "média", round(soma / provas, 1))
> print("Média geral:", round(total / (alunos * provas), 1))
> ```
>
> **2. Maior nota e posição:**
>
> ```python
> notas = [[7.0, 8.0, 6.5, 9.0], [5.5, 6.0, 7.0, 4.0], [9.0, 9.5, 8.0, 10.0]]
> maior = notas[0][0]
> linha_maior = 0
> coluna_maior = 0
> for i in range(len(notas)):
>     for j in range(len(notas[i])):
>         if notas[i][j] > maior:
>             maior = notas[i][j]
>             linha_maior = i
>             coluna_maior = j
> print("Maior nota:", maior, "| aluno", linha_maior + 1, "| prova", coluna_maior + 1)
> ```
>
> A saída é `Maior nota: 10.0 | aluno 3 | prova 4`.
>
> **3. Diagonal principal** (o resultado é `15`):
>
> ```python
> matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
> soma = 0
> for i in range(len(matriz)):
>     soma = soma + matriz[i][i]
> print(soma)
> ```
>
> Só precisa de **um** laço, porque na diagonal a linha e a coluna são o mesmo índice.
>
> **4. Tabuada em tabela:**
>
> ```python
> tabuada = []
> for i in range(5):
>     linha = []
>     for j in range(5):
>         linha.append((i + 1) * (j + 1))
>     tabuada.append(linha)
>
> for linha in tabuada:
>     for valor in linha:
>         print(str(valor).ljust(4), end="")
>     print()
> ```
>
> **5. Filtrar o extrato:**
>
> ```python
> def filtrar_por_tipo(extrato, tipo):
>     resultado = []
>     for linha in extrato:
>         if linha[1] == tipo:
>             resultado.append(linha)
>     return resultado
> ```
>
> Com o extrato do exemplo, `filtrar_por_tipo(extrato, "Recusada")` devolve as duas linhas recusadas.

## Erros comuns

- **`IndexError`**: pedir uma linha ou coluna que não existe, ou trocar a ordem dos índices (`notas[coluna][linha]`).
- **Contar colunas com `len(notas)`**: `len(notas)` é a quantidade de **linhas**. Para as colunas, use `len(notas[0])`.
- **Inverter os laços** sem perceber: com a linha no laço de fora, percorre por linhas. Com a coluna no laço de fora, percorre por colunas.
- **Acumulador no lugar errado**: o `soma = 0` da média por linha precisa ficar **dentro** do laço de fora.
- **Criar a matriz com `[[0] * 3] * 3`**: todas as linhas são a mesma lista, e mudar uma muda todas.
- **Esquecer o `print()` no fim de cada linha**: a tabela sai toda em uma linha só.
- **Comparar o tipo com letras diferentes**: `"Deposito"` e `"Depósito"` são textos diferentes, e o total sai zero. Escreva os tipos sempre do mesmo jeito.
- **Confiar na posição sem conferir**: se a ordem das colunas mudar, todos os `linha[3]` do programa deixam de funcionar.

## Para revisar

> [!question] Perguntas
>
> 1. O que é uma matriz? Como ela é representada em Python?
> 2. Como acessar o valor da 2ª linha e 3ª coluna?
> 3. Por que precisamos de dois laços para percorrer uma matriz?
> 4. O que muda quando invertemos a ordem dos dois laços?
> 5. Por que `[[0] * 3] * 3` é uma forma perigosa de criar uma matriz?
> 6. Quando é melhor usar uma matriz e quando é melhor usar uma lista de dicionários?
>
> > [!success]- Respostas
> >
> > 1. Uma tabela de linhas e colunas. Em Python, é uma lista de listas.
> > 2. `matriz[1][2]`, porque os dois índices começam em 0.
> > 3. Um laço percorre as linhas, e outro, dentro dele, percorre as colunas de cada linha.
> > 4. O de fora define a direção: com as linhas no laço de fora, percorremos linha por linha. Com as colunas no de fora, percorremos coluna por coluna.
> > 5. Porque as três linhas são a mesma lista repetida. Mudar um valor em uma linha muda todas as outras.
> > 6. A matriz serve para tabelas em que todas as células têm o mesmo sentido (como notas ou grades). A lista de dicionários é melhor quando cada linha é um registro com campos de papéis diferentes, porque o acesso é pelo nome do campo.

## Próxima aula

O mini-banco está pronto: funções, contas, arquivo e extrato. Mas será que ele **funciona de verdade**? Na [[uc1.13 - Testes e debug|próxima aula]], vamos aprender a **caçar erros**: o teste de mesa, os tipos de erro, o depurador e a importância de um código claro, usando programas com defeitos escondidos.
