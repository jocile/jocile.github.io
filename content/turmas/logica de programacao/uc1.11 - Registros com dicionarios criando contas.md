---
title: "uc1.11 - Registros com dicionários: criando contas"
date: 2026-12-14
draft: false
tags:
  - logica/aulas/uc1
  - python/dicionarios
  - mini-banco
  - senac
description: "Registros com dicionários em Python: guardar os dados de uma conta juntos, cadastrar, buscar e listar contas e gravar em arquivo, no mini-banco."
uc: 1
aula: 11
---

> [!abstract] Resumo da aula
> Nesta aula, o mini-banco ganha **contas de verdade**. Aprendemos o conceito de **registro** e o **dicionário** do Python, que guarda os dados de uma conta juntos. Criamos funções para cadastrar, buscar e listar contas, montamos um menu no terminal e gravamos as contas em um **arquivo**, para que os dados não se percam quando o programa fecha.

Na [[uc1.10 - Desafio do sistema bancario saldo de transacoes|Aula 10]], a conta era só um número, o saldo. Um banco precisa guardar **vários dados** de cada cliente. Hoje descobrimos como.

## O problema: vários dados de uma conta

> [!todo] Em grupos de 3
> Quais **dados** uma conta bancária precisa ter? E como guardar **várias contas** usando só o que já conhecemos (variáveis e listas)? Anotem as ideias e os problemas que enxergam.

> [!success]- Conversa de fechamento
> Os dados básicos são o **número** da conta, o **titular** e o **saldo**. Com o que sabemos, a saída é usar **listas paralelas**, uma para cada dado:
>
> ```python
> numeros = [1001, 1002]
> titulares = ["Ana", "Bia"]
> saldos = [150.0, 80.5]
> ```
>
> Funciona, mas dá trabalho e tem riscos:
>
> - **Um dado novo** (como a agência) exige **mais uma lista** em todo o programa.
> - As listas precisam ficar **sempre alinhadas**: se uma for ordenada ou tiver um elemento removido sem as outras, os dados de contas diferentes se misturam, como vimos na aula 7.
> - Para passar uma conta a uma função, é preciso enviar **três listas** e o índice.
>
> Seria melhor ter **um objeto só por conta**, com todos os dados dentro.

## Registro e dicionário

> [!info] Registro
> Um **registro** é um conjunto de **campos** que descrevem **um item**: os dados de uma conta, de um aluno, de um produto. Cada campo tem um **nome** e um **valor**.

Em Python, o registro é representado por um **dicionário**: uma coleção de pares **chave** e **valor**, escrita entre chaves `{}`. A chave é o nome do campo, e o valor é o dado.

```python
conta = {"numero": 1001, "titular": "Ana", "saldo": 150.0}
print(conta["titular"])
print(conta["saldo"])
```

Saída: `Ana` e `150.0`. Em vez de um **índice** (como em uma lista), o dicionário usa a **chave** entre colchetes para acessar o valor.

### Alterar, acrescentar e conferir

```python
conta["saldo"] = 200.0
conta["agencia"] = "0001"
print(conta)
```

Saída: `{'numero': 1001, 'titular': 'Ana', 'saldo': 200.0, 'agencia': '0001'}`. Atribuir a uma chave **existente** troca o valor. Atribuir a uma chave **nova** acrescenta um campo.

```python
print("saldo" in conta)
print("telefone" in conta)
print(conta.get("telefone", "não informado"))
```

Saída: `True`, `False` e `não informado`. O operador `in` confere se a **chave** existe. O `get` devolve o valor da chave, ou o valor padrão (segundo argumento) se ela não existir.

> [!warning] Chave que não existe
> Pedir `conta["telefone"]` quando o campo não existe interrompe o programa com `KeyError: 'telefone'`. Atenção às letras: `"Saldo"` e `"saldo"` são chaves **diferentes**. Dentro de colchetes, a chave é um **texto** e precisa de aspas: `conta[saldo]` procura uma variável chamada `saldo`.

Para percorrer todos os campos:

```python
for campo in conta:
    print(campo, "->", conta[campo])
```

## Lista de registros

Para guardar **várias contas**, usamos uma **lista de dicionários**:

```python
contas = [
    {"numero": 1001, "titular": "Ana", "saldo": 150.0},
    {"numero": 1002, "titular": "Bia", "saldo": 80.5},
]
print(contas[1]["titular"])
print(contas[0]["saldo"] + contas[1]["saldo"])
```

> [!success]- Resposta
> Mostra `Bia` e `230.5`. `contas[1]` é o segundo dicionário, e `["titular"]` escolhe um campo dentro dele.

Para percorrer as contas, o `for` entrega cada dicionário:

```python
for conta in contas:
    print(conta["numero"], conta["titular"], conta["saldo"])
```

> [!warning] Dicionário não é copiado com `=`
> Na aula 2, vimos que `y = x` guarda uma **cópia** do número. Com listas e dicionários é diferente: as duas variáveis passam a apontar para o **mesmo** dicionário.
>
> ```python
> a = {"saldo": 100}
> b = a
> b["saldo"] = 0
> print(a["saldo"])
> ```
>
> O `print` mostra `0`, porque `a` e `b` são a **mesma** conta. Para fazer uma cópia independente, use `b = a.copy()`.

## As funções do cadastro

Vamos organizar o cadastro em funções, como na aula 8. A função `aplicar_transacao` reaproveita a regra `pode_aplicar` da aula 10.

```python
def pode_aplicar(saldo, valor):
    # regra da aula 10
    if valor == 0:
        return False
    if valor < 0 and abs(valor) > saldo:
        return False
    return True

def criar_conta(numero, titular, saldo_inicial):
    titular = titular.strip()
    if numero <= 0 or titular == "" or ";" in titular or saldo_inicial < 0:
        return None
    return {"numero": numero, "titular": titular, "saldo": float(saldo_inicial)}

def buscar_conta(contas, numero):
    for conta in contas:
        if conta["numero"] == numero:
            return conta
    return None

def cadastrar_conta(contas, numero, titular, saldo_inicial):
    if buscar_conta(contas, numero) is not None:
        return False
    conta = criar_conta(numero, titular, saldo_inicial)
    if conta is None:
        return False
    contas.append(conta)
    return True

def aplicar_transacao(conta, valor):
    if pode_aplicar(conta["saldo"], valor):
        conta["saldo"] = conta["saldo"] + valor
        return True
    return False

def mostrar_conta(conta):
    print("Conta", conta["numero"], "|", conta["titular"], "| saldo", conta["saldo"])

def listar_contas(contas):
    if len(contas) == 0:
        print("Nenhuma conta cadastrada.")
    for conta in contas:
        mostrar_conta(conta)
```

Pontos para observar:

- `criar_conta` **valida** os dados e devolve `None` se algum for inválido. O `.strip()` remove os espaços das pontas do texto, para que um titular só com espaços seja considerado vazio. O `;` é recusado porque vai servir de separador no arquivo.
- `buscar_conta` devolve o **dicionário** da conta, e não uma cópia. Por isso, mudar `conta["saldo"]` dentro de `aplicar_transacao` muda a conta que está na lista.
- `cadastrar_conta` e `aplicar_transacao` **alteram** os dados que recebem. Por isso têm nome de ação e devolvem `True` ou `False`, avisando se deu certo.
- `is not None` é o contrário de `is None`: confere se algo foi encontrado.

## O menu do mini-banco

Com as funções prontas, o programa principal fica curto. Um laço `while True` mostra o menu até o usuário escolher sair:

```python
contas = []

while True:
    print()
    print("1. Cadastrar conta")
    print("2. Buscar conta")
    print("3. Listar contas")
    print("4. Aplicar transação")
    print("0. Sair")
    opcao = input("Opção: ")

    if opcao == "1":
        numero = int(input("Número da conta: "))
        titular = input("Titular: ")
        saldo = float(input("Saldo inicial: "))
        if cadastrar_conta(contas, numero, titular, saldo):
            print("Conta cadastrada.")
        else:
            print("Não foi possível cadastrar (dados inválidos ou número repetido).")
    elif opcao == "2":
        numero = int(input("Número da conta: "))
        conta = buscar_conta(contas, numero)
        if conta is None:
            print("Conta não encontrada.")
        else:
            mostrar_conta(conta)
    elif opcao == "3":
        listar_contas(contas)
    elif opcao == "4":
        numero = int(input("Número da conta: "))
        conta = buscar_conta(contas, numero)
        if conta is None:
            print("Conta não encontrada.")
        else:
            valor = float(input("Valor (positivo deposita, negativo saca): "))
            if aplicar_transacao(conta, valor):
                print("Transação aplicada. Saldo:", conta["saldo"])
            else:
                print("Transação recusada.")
    elif opcao == "0":
        break
    else:
        print("Opção inválida.")
```

## Gravar em arquivo

Se o programa fechar, a lista `contas` some da memória. Para **não perder os dados**, gravamos as contas em um **arquivo de texto**, uma conta por linha, com os campos separados por `;`:

```text
1001;Ana;150.0
1002;Bia;80.5
```

```python
def salvar_contas(contas, nome_arquivo):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for conta in contas:
            linha = str(conta["numero"]) + ";" + conta["titular"] + ";" + str(conta["saldo"]) + "\n"
            arquivo.write(linha)

def carregar_contas(nome_arquivo):
    contas = []
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(";")
                contas.append({"numero": int(partes[0]), "titular": partes[1], "saldo": float(partes[2])})
    except FileNotFoundError:
        pass
    return contas
```

- `open(nome, "w", ...)` abre o arquivo para **escrever**. O `"w"` **apaga** o conteúdo anterior. Com `"r"`, abre para **ler**.
- O bloco `with ... as arquivo:` **fecha o arquivo sozinho** no final. Sem ele, é fácil esquecer de fechar.
- `"\n"` marca o fim de cada linha. Ao ler, `.strip()` tira esse `\n`, e `.split(";")` separa a linha em uma lista com os campos.
- Tudo que vem do arquivo é **texto**, então convertemos com `int()` e `float()`.
- O `try` e o `except` tratam um erro previsto: se o arquivo ainda não existe (a primeira vez que o programa roda), o Python executa o `except` em vez de interromper o programa, e a lista começa vazia.

> [!warning] No Colab, os arquivos não duram
> No Google Colab, os arquivos criados ficam **só na sessão**. Se a sessão for reiniciada, eles são apagados. Para guardar de verdade, baixe o arquivo ou salve no Google Drive. Em um computador comum, o arquivo fica gravado onde o programa foi executado.

## Pratique no Colab: o cadastro de contas

Use o notebook da aula no Google Colab ([[Python com Colab]]). Os desafios estão na nota [[Desafio bancario criando contas]], e há mais sobre dicionários em [[Dicionarios|Dicionários em Python]]. Em grupos, comece pelo nível que preferir.

> [!todo] Nível 1: completar a busca
>
> ```python
> def buscar_conta(contas, numero):
>     for conta ______ contas:
>         if conta["numero"] ______ numero:
>             return ______
>     return ______
> ```

> [!success]- Resposta do nível 1
> As lacunas são `in`, `==`, `conta` e `None`. Teste buscando um número que existe e outro que não existe.

> [!todo] Nível 2: cadastro, busca e listagem
> Programe `criar_conta`, `buscar_conta`, `cadastrar_conta`, `mostrar_conta` e `listar_contas` e o **menu** com as opções de cadastrar, buscar e listar. Depois acrescente a opção de **aplicar transação**, usando a função da aula 10.

> [!todo] Nível 3: guardar em arquivo
> Faça o programa **carregar** as contas do arquivo ao iniciar e **salvar** ao escolher sair. Execute duas vezes e confira se as contas cadastradas na primeira vez aparecem na segunda.

> [!success]- Dica para o nível 3
> No programa principal, troque `contas = []` por `contas = carregar_contas("contas.txt")`, e chame `salvar_contas(contas, "contas.txt")` imediatamente antes do `break` da opção `0`. Lembre-se de que, no Colab, o arquivo some se a sessão for reiniciada.

### Trocar de protótipo e tentar quebrar

> [!todo] Teste do outro grupo
> Troque de protótipo com outro grupo e tente **quebrar** o programa deles. Tente, por exemplo:
>
> - cadastrar um **número repetido**, o número `0` ou um número negativo;
> - cadastrar um titular **vazio** ou só com **espaços**;
> - cadastrar um saldo inicial **negativo**;
> - cadastrar um titular com `;`;
> - **buscar** uma conta que não existe e **listar** sem nenhuma conta;
> - aplicar um **saque maior** que o saldo e uma transação de **valor zero**.
>
> Anote cada problema encontrado em uma tabela: **o que digitou**, **o que esperava** e **o que aconteceu**. Entregue ao outro grupo, que decide o que corrigir.

## Exercícios para treinar

1. **Contagem de animais.** Leia nomes de animais até digitar `fim` e mostre quantas vezes **cada animal** apareceu. Use um dicionário em que a chave é o animal e o valor é a contagem.
2. **Estoque da loja.** Uma loja de materiais de construção tem este estoque: cimento 40, cal 50, tijolo 15000, areia 200 e telha 25650. Leia movimentações até digitar `acabou`: o **material**, o **tipo** (`entrada` ou `saida`) e a **quantidade**. A entrada soma ao estoque. A saída só é aceita se houver estoque suficiente. Recuse material desconhecido e quantidade menor ou igual a zero. No fim, mostre o estoque.
3. **Funções sobre as contas.** Escreva `total_de_saldos(contas)` e `conta_mais_rica(contas)` (que devolve a **conta**, e não só o saldo, ou `None` se a lista estiver vazia).
4. **Ordenar as contas.** Ordene a lista de contas por saldo, do maior para o menor, com o método da bolha da aula 7. Compare com a aula 7: agora basta trocar **um** elemento de lugar, e não duas listas.

> [!success]- Soluções
> **1. Contagem de animais:**
>
> ```python
> contagem = {}
> animal = input("Animal (ou fim): ").lower()
> while animal != "fim":
>     contagem[animal] = contagem.get(animal, 0) + 1
>     animal = input("Animal (ou fim): ").lower()
> for animal in contagem:
>     print(animal, ":", contagem[animal])
> ```
>
> O `get(animal, 0)` devolve a contagem atual, ou `0` se o animal ainda não apareceu.
>
> **2. Estoque da loja:**
>
> ```python
> estoque = {"cimento": 40, "cal": 50, "tijolo": 15000, "areia": 200, "telha": 25650}
>
> material = input("Material (ou acabou): ").lower()
> while material != "acabou":
>     if material not in estoque:
>         print("Material desconhecido.")
>     else:
>         tipo = input("Tipo (entrada ou saida): ").lower()
>         quantidade = int(input("Quantidade: "))
>         if quantidade <= 0:
>             print("Quantidade inválida.")
>         elif tipo == "entrada":
>             estoque[material] = estoque[material] + quantidade
>         elif tipo == "saida" and quantidade <= estoque[material]:
>             estoque[material] = estoque[material] - quantidade
>         else:
>             print("Movimentação recusada.")
>     material = input("Material (ou acabou): ").lower()
>
> for material in estoque:
>     print(material, ":", estoque[material])
> ```
>
> Repare que a estrutura é a mesma do saldo da aula 10: a saída maior que o estoque é a "saldo insuficiente" do estoque.
>
> **3. Funções sobre as contas:**
>
> ```python
> def total_de_saldos(contas):
>     total = 0
>     for conta in contas:
>         total = total + conta["saldo"]
>     return total
>
> def conta_mais_rica(contas):
>     if len(contas) == 0:
>         return None
>     maior = contas[0]
>     for conta in contas:
>         if conta["saldo"] > maior["saldo"]:
>             maior = conta
>     return maior
> ```
>
> **4. Ordenar por saldo, do maior para o menor:**
>
> ```python
> for volta in range(len(contas) - 1):
>     for i in range(len(contas) - 1 - volta):
>         if contas[i]["saldo"] < contas[i + 1]["saldo"]:
>             aux = contas[i]
>             contas[i] = contas[i + 1]
>             contas[i + 1] = aux
> ```
>
> Com o dicionário, o número, o titular e o saldo de cada conta **andam juntos**, sem risco de desalinhar.

## Erros comuns

- **`KeyError`**: pedir uma chave que não existe, ou escrever com letras diferentes (`"Saldo"` no lugar de `"saldo"`).
- **Esquecer as aspas na chave**: `conta[saldo]` procura uma variável chamada `saldo`.
- **Usar ponto no lugar de colchetes**: `conta.saldo` dá `AttributeError`. No dicionário, o acesso é `conta["saldo"]`.
- **Achar que `b = a` copia o dicionário**: as duas variáveis passam a apontar para a mesma conta.
- **Comparar texto com número na busca**: `input()` devolve texto. Se o número digitado não for convertido com `int()`, `conta["numero"] == numero` é sempre falso, e a conta nunca é encontrada.
- **Abrir o arquivo com `"w"` para ler**: apaga o conteúdo. Para ler, use `"r"`.
- **Esquecer o `"\n"` ao gravar**: as contas ficam todas na mesma linha.
- **Não converter ao ler o arquivo**: tudo vem como texto, e `float` e `int` são necessários para usar os valores em contas.
- **Não validar antes de cadastrar**: número repetido, titular vazio e saldo negativo entram na lista e causam erros depois.

## Para revisar

> [!question] Perguntas
>
> 1. O que é um registro? Dê um exemplo.
> 2. Qual a vantagem de um dicionário sobre listas paralelas para guardar os dados de uma conta?
> 3. Como se lê e como se altera o saldo de `conta`?
> 4. O que significa um `KeyError`?
> 5. Depois de `b = a` (dois dicionários), o que acontece com `a` ao mudar `b["saldo"]`?
> 6. O que faz `open("contas.txt", "w")`? E o `with`?
>
> > [!success]- Respostas
> >
> > 1. É um conjunto de campos que descrevem um item. Por exemplo, uma conta com número, titular e saldo.
> > 2. Os dados de uma conta ficam juntos em um só objeto, sem risco de desalinhar. Acrescentar um campo novo não exige criar outra lista.
> > 3. Lê-se com `conta["saldo"]` e altera-se com `conta["saldo"] = novo_valor`.
> > 4. Que o programa pediu uma chave que não existe no dicionário.
> > 5. `a` também muda, porque `a` e `b` apontam para o mesmo dicionário. Para uma cópia independente, use `a.copy()`.
> > 6. Abre o arquivo para escrita e **apaga** o conteúdo anterior. O `with` fecha o arquivo automaticamente ao terminar o bloco.

## Próxima aula

As contas já estão guardadas e podem ser buscadas. Mas um banco também precisa mostrar o **extrato**: a lista de movimentações de uma conta, com data, tipo, valor e saldo. Na [[uc1.12 - Matrizes e tabelas extrato de transacoes|próxima aula]], vamos aprender as **matrizes** (listas de listas) para representar tabelas, e fazer o extrato do mini-banco.
