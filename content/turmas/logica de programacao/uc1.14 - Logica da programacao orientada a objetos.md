---
title: uc1.14 - Lógica da programação orientada a objetos
date: 2026-12-17
draft: false
tags:
  - logica/aulas/uc1
  - python/poo
  - mini-banco
  - senac
description: "Programação orientada a objetos em Python: classes, objetos, atributos e métodos, aplicados à conta do mini-banco e testados com os casos da aula 13."
uc: 1
aula: 14
---

> [!abstract] Resumo da aula
> Nesta aula, conhecemos uma nova forma de organizar programas: a **programação orientada a objetos (POO)**. Em vez de guardar os dados de uma conta em um dicionário e as ações em funções soltas, juntamos **dados e ações em um só lugar**, a **classe**. Criamos a classe `Conta` do mini-banco, com depositar e sacar, e a testamos com a tabela de casos da aula 13.

Na [[uc1.13 - Testes e debug|Aula 13]], aprendemos a testar e a achar defeitos. Hoje olhamos o mini-banco por outro ângulo: **como organizar** o código para que dados e regras fiquem juntos.

## Antes de ver a técnica: no papel

> [!todo] Em duplas
> Reescreva o **cadastro de clientes do banco** no papel. Liste **que dados** cada conta guarda e **que ações** ela faz (depositar, sacar, mostrar o saldo...). Atenção: **não use** a palavra "classe". Depois, compare com o que fizemos no mini-banco: onde estão os dados? E as ações?

> [!success]- Conversa de fechamento
> Os **dados** de uma conta são o número, o titular e o saldo, e as **ações** são depositar, sacar e mostrar. Tudo isso **pertence à mesma coisa**: a conta.
>
> No mini-banco, os dados ficam em um **dicionário** e as ações ficam em **funções soltas** (`aplicar_transacao`, `mostrar_conta`) que recebem a conta como parâmetro. Funciona, mas dados e regras ficam **separados**: quem usa precisa lembrar de chamar a função certa com o dicionário certo.
>
> A POO propõe **juntar** os dois.

## Programação orientada a objetos

> [!info] Os quatro termos
>
> - **Classe**: o **molde** que descreve como são e o que fazem as coisas de um tipo. É como a ficha de cadastro em branco.
> - **Objeto**: uma coisa **criada** a partir da classe. É uma ficha preenchida: a conta da Ana.
> - **Atributos**: os **dados** do objeto (número, titular, saldo).
> - **Métodos**: as **ações** do objeto, que são funções que pertencem à classe (depositar, sacar).

## Primeira classe

```python
class Conta:
    def __init__(self, numero, titular, saldo):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    def mostrar(self):
        print("Conta", self.numero, "|", self.titular, "| saldo", self.saldo)

ana = Conta(1001, "Ana", 150.0)
bia = Conta(1002, "Bia", 80.5)
ana.mostrar()
bia.mostrar()
print(ana.saldo)
```

Saída:

```text
Conta 1001 | Ana | saldo 150.0
Conta 1002 | Bia | saldo 80.5
150.0
```

Vamos entender cada parte:

- `class Conta:` define a classe. Por convenção, o nome começa com letra **maiúscula**.
- `__init__` (com **dois sublinhados** de cada lado) é o **construtor**: roda automaticamente quando um objeto é criado, recebe os dados e os guarda nos **atributos**.
- `self` é **o próprio objeto**. Em `self.saldo = saldo`, o `self.saldo` é o atributo do objeto, e o `saldo` é o parâmetro. Todo método recebe o `self` como **primeiro** parâmetro.
- `Conta(1001, "Ana", 150.0)` **cria** um objeto, passando os dados para o `__init__` (o `self` é enviado sozinho).
- `ana.saldo` lê um **atributo**. `ana.mostrar()` chama um **método**.

Cada objeto tem os **seus próprios** dados: `ana` e `bia` são duas contas independentes, criadas do mesmo molde.

### Comparando com o dicionário

| | Dicionário e funções | Objeto |
| --- | --- | --- |
| Criar | `{"numero": 1001, "titular": "Ana", "saldo": 150.0}` | `Conta(1001, "Ana", 150.0)` |
| Ler um dado | `conta["saldo"]` | `conta.saldo` |
| Mostrar | `mostrar_conta(conta)` | `conta.mostrar()` |

> [!warning] Cuidado com o `self`
> Se esquecer o `self` na definição de um método (`def mostrar():`), o Python mostra `TypeError: Conta.mostrar() takes 0 positional arguments but 1 was given`. E se esquecer o `self.` ao guardar um dado (`saldo = saldo` em vez de `self.saldo = saldo`), a variável some quando o `__init__` termina e o objeto fica sem o atributo.

## Métodos: depositar e sacar

Agora a conta ganha as **ações** com as regras do banco. Cada método devolve `True` se a operação foi aceita e `False` se foi recusada:

```python
class Conta:
    def __init__(self, numero, titular, saldo_inicial):
        self.numero = numero
        self.titular = titular
        self.saldo = float(saldo_inicial)

    def depositar(self, valor):
        if valor <= 0:
            return False
        self.saldo = self.saldo + valor
        return True

    def sacar(self, valor):
        if valor <= 0 or valor > self.saldo:
            return False
        self.saldo = self.saldo - valor
        return True

    def mostrar(self):
        print("Conta", self.numero, "|", self.titular, "| saldo", self.saldo)
```

Preveja o que este trecho mostra:

```python
conta = Conta(1001, "Ana", 100)
print(conta.sacar(30))
print(conta.saldo)
print(conta.sacar(500))
print(conta.saldo)
print(conta.depositar(-5))
```

> [!success]- Resposta
> Mostra `True`, `70.0`, `False`, `70.0` e `False`, um por linha. O saque de 30 é aceito e o saldo cai para 70. O saque de 500 é recusado e o saldo **não muda**. O depósito de `-5` é recusado.

Repare na grande vantagem: a **regra do saque está dentro da conta**. Quem usa a classe não precisa lembrar de chamar `pode_aplicar` antes: basta chamar `conta.sacar(valor)`, e a conta se protege. Os dados só mudam pelos métodos.

### Validar antes de criar

O construtor `__init__` sempre cria o objeto. Para não criar contas inválidas, usamos uma função, como no cadastro da aula 11, que devolve `None` quando os dados não servem:

```python
def criar_conta(numero, titular, saldo_inicial):
    titular = titular.strip()
    if numero <= 0 or titular == "" or saldo_inicial < 0:
        return None
    return Conta(numero, titular, saldo_inicial)
```

## Vários objetos

Uma lista pode guardar vários objetos, e a busca é parecida com a que fizemos com dicionários:

```python
contas = []
contas.append(Conta(1001, "Ana", 150))
contas.append(Conta(1002, "Bia", 80.5))

def buscar_conta(contas, numero):
    for conta in contas:
        if conta.numero == numero:
            return conta
    return None

conta = buscar_conta(contas, 1002)
conta.depositar(20)
conta.mostrar()
```

Saída: `Conta 1002 | Bia | saldo 100.5`.

> [!info] Objetos também não são copiados com `=`
> Como com listas e dicionários, `b = a` faz as duas variáveis apontarem para o **mesmo** objeto. A conta encontrada por `buscar_conta` é a **mesma** que está na lista, e por isso o depósito altera a conta da lista.

## Testar a classe

Os casos de teste da função `sacar` da aula 13 servem para testar o **método**. Agora precisamos conferir **duas coisas** em cada caso: se o saque foi aceito e qual ficou o saldo.

```python
def conferir(obtido, esperado):
    if obtido == esperado:
        print("OK")
    else:
        print("ERRO: obtido", obtido, "esperado", esperado)

def testar_saque(saldo, valor, aceito_esperado, saldo_esperado):
    conta = Conta(1, "Teste", saldo)
    aceito = conta.sacar(valor)
    conferir(aceito, aceito_esperado)
    conferir(conta.saldo, saldo_esperado)
```

| Caso | Saldo | Valor | Aceito esperado | Saldo final esperado |
| --- | --- | --- | --- | --- |
| Normal | 100 | 30 | `True` | `70.0` |
| Borda: saque igual ao saldo | 100 | 100 | `True` | `0.0` |
| Saque maior que o saldo | 100 | 101 | `False` | `100.0` |
| Valor zero | 100 | 0 | `False` | `100.0` |
| Valor negativo | 100 | -50 | `False` | `100.0` |
| Saldo zero | 0 | 1 | `False` | `0.0` |
| Decimais | 100.5 | 0.5 | `True` | `100.0` |

```python
testar_saque(100, 30, True, 70.0)
testar_saque(100, 100, True, 0.0)
testar_saque(100, 101, False, 100.0)
testar_saque(100, 0, False, 100.0)
testar_saque(100, -50, False, 100.0)
testar_saque(0, 1, False, 0.0)
testar_saque(100.5, 0.5, True, 100.0)
```

Se a classe estiver certa, as 14 linhas mostram `OK`.

## Dados e funções ou objetos?

Nenhuma das duas formas substitui a outra por completo. Elas são **paradigmas** (jeitos de organizar um programa) diferentes:

| | Funções e dicionários | Objetos |
| --- | --- | --- |
| Foco | as **ações**: o programa é uma sequência de funções | as **coisas**: o programa é um conjunto de objetos que se comunicam |
| Vantagem | simples e direta para programas pequenos | dados e regras **juntos**; é fácil criar muitos objetos do mesmo tipo |
| Custo | dados e regras ficam separados e podem se desencontrar | mais conceitos e mais código para resolver problemas pequenos |

A POO tem outros conceitos importantes, como **herança** e **polimorfismo**, que ficam para estudos futuros. O que importa hoje é a ideia central: **juntar dados e ações** de uma mesma coisa.

## Pratique no Colab: a classe Conta

Use o notebook da aula no Google Colab ([[Python com Colab]]). Há mais sobre o tema em [[Logica da Programação Orientada a Objetos]] e o exemplo do banco em [[Sistema bancário com POO]]. Em grupos, comece pelo nível que preferir.

> [!todo] Nível 1: completar a classe
>
> ```python
> class Conta:
>     def __init__(______, numero, titular, saldo_inicial):
>         self.numero = numero
>         self.titular = ______
>         self.saldo = float(saldo_inicial)
>
>     def depositar(self, valor):
>         if valor <= 0:
>             return False
>         self.saldo = ______ + valor
>         return True
> ```

> [!success]- Resposta do nível 1
> As lacunas são `self`, `titular` e `self.saldo`. Crie uma conta e teste `depositar(50)` (`True`, saldo aumenta) e `depositar(-5)` (`False`, saldo não muda).

> [!todo] Nível 2: a classe completa e os testes
> Escreva a classe `Conta` com `depositar`, `sacar` e `mostrar`, e rode os testes da tabela com `testar_saque`. Corrija o que falhar.

> [!todo] Nível 3: o extrato dentro da conta
> Dê à conta um atributo `extrato`, uma lista (que será a matriz da aula 12). A cada depósito ou saque, **aceito ou recusado**, o método acrescenta uma linha `[data, tipo, valor, saldo]`. Escreva também o método `mostrar_extrato`.

> [!success]- Possível solução do nível 3
>
> ```python
> class Conta:
>     def __init__(self, numero, titular, saldo_inicial):
>         self.numero = numero
>         self.titular = titular
>         self.saldo = float(saldo_inicial)
>         self.extrato = []
>
>     def depositar(self, valor, data):
>         if valor <= 0:
>             self.extrato.append([data, "Recusada", abs(valor), self.saldo])
>             return False
>         self.saldo = self.saldo + valor
>         self.extrato.append([data, "Depósito", valor, self.saldo])
>         return True
>
>     def sacar(self, valor, data):
>         if valor <= 0 or valor > self.saldo:
>             self.extrato.append([data, "Recusada", abs(valor), self.saldo])
>             return False
>         self.saldo = self.saldo - valor
>         self.extrato.append([data, "Saque", valor, self.saldo])
>         return True
>
>     def mostrar_extrato(self):
>         for linha in self.extrato:
>             print(linha[0], linha[1], linha[2], linha[3])
>
> conta = Conta(1001, "Ana", 50)
> conta.depositar(100.0, "01/12")
> conta.sacar(30.0, "02/12")
> conta.sacar(500.0, "03/12")
> conta.sacar(0.0, "04/12")
> conta.depositar(50.0, "05/12")
> conta.mostrar_extrato()
> ```
>
> A saída reproduz o extrato da aula 12:
>
> ```text
> 01/12 Depósito 100.0 150.0
> 02/12 Saque 30.0 120.0
> 03/12 Recusada 500.0 120.0
> 04/12 Recusada 0.0 120.0
> 05/12 Depósito 50.0 170.0
> ```

## Preparar a mostra final

Na aula 15, cada grupo **apresenta** o mini-banco em até **5 minutos** e recebe a revisão de outro grupo. Prepare:

- uma **demonstração** do programa funcionando, com um caso normal e um caso inválido;
- a **explicação de duas decisões de lógica** que o grupo tomou (por exemplo, a regra do saque, a escolha entre dicionário e classe, o formato do extrato);
- a **tabela de casos de teste**, com o esperado e o obtido;
- **um defeito** que o grupo encontrou e corrigiu, e como o achou.

> [!tip] Opcional: migrar para a classe
> Se o grupo quiser, pode **migrar** o mini-banco de dicionários para a classe `Conta`. No menu, as chamadas passam a ser `conta.depositar(valor, data)` e `conta.mostrar()` em vez de `aplicar_transacao(conta, valor)` e `mostrar_conta(conta)`. Mas só faça isso se der tempo de **testar tudo de novo**.

## Exercícios para treinar

1. **Retângulo.** Crie a classe `Retangulo(base, altura)` com os métodos `area()`, `perimetro()` e `eh_quadrado()`.
2. **Aluno.** Crie a classe `Aluno(nome)` com uma lista de notas e os métodos `adicionar_nota(nota)` (só aceita de 0 a 10 e devolve `True` ou `False`), `media()` e `situacao()` (`Aprovado` com média 7 ou mais, `Recuperação` de 5 até menos de 7 e `Reprovado` abaixo disso).
3. **Produto.** Crie a classe `Produto(nome, preco, estoque)` com os métodos `vender(quantidade)` (só vende se houver estoque suficiente e a quantidade for positiva) e `repor(quantidade)`. Ambos devolvem `True` ou `False`.
4. **Pedido da cantina.** Crie a classe `Pedido` com os métodos `adicionar_item(preco, quantidade)`, `total()` (com 10% de desconto quando passa de 50) e `troco(pago)`.

> [!success]- Soluções e conferências
> **1. `Retangulo`** (`Retangulo(3, 4)` dá área `12`, perímetro `14` e `False` em `eh_quadrado`; `Retangulo(2, 2)` dá `True`):
>
> ```python
> class Retangulo:
>     def __init__(self, base, altura):
>         self.base = base
>         self.altura = altura
>
>     def area(self):
>         return self.base * self.altura
>
>     def perimetro(self):
>         return 2 * (self.base + self.altura)
>
>     def eh_quadrado(self):
>         return self.base == self.altura
> ```
>
> **2. `Aluno`** (com as notas 7, 8 e 6, a média é `7.0` e a situação é `Aprovado`; `adicionar_nota(11)` devolve `False` e não altera a lista):
>
> ```python
> class Aluno:
>     def __init__(self, nome):
>         self.nome = nome
>         self.notas = []
>
>     def adicionar_nota(self, nota):
>         if nota < 0 or nota > 10:
>             return False
>         self.notas.append(nota)
>         return True
>
>     def media(self):
>         if len(self.notas) == 0:
>             return None
>         return sum(self.notas) / len(self.notas)
>
>     def situacao(self):
>         media = self.media()
>         if media is None:
>             return "Sem notas"
>         elif media >= 7:
>             return "Aprovado"
>         elif media >= 5:
>             return "Recuperação"
>         else:
>             return "Reprovado"
> ```
>
> **3. `Produto`** (`Produto("cimento", 35.0, 40)`: `vender(10)` dá `True` e estoque `30`; depois `vender(31)` dá `False`):
>
> ```python
> class Produto:
>     def __init__(self, nome, preco, estoque):
>         self.nome = nome
>         self.preco = preco
>         self.estoque = estoque
>
>     def vender(self, quantidade):
>         if quantidade <= 0 or quantidade > self.estoque:
>             return False
>         self.estoque = self.estoque - quantidade
>         return True
>
>     def repor(self, quantidade):
>         if quantidade <= 0:
>             return False
>         self.estoque = self.estoque + quantidade
>         return True
> ```
>
> **4. `Pedido`** (com 4 itens de 18.90, o total é `68.04` e o troco para 100 é `31.96`):
>
> ```python
> class Pedido:
>     def __init__(self):
>         self.itens = []
>
>     def adicionar_item(self, preco, quantidade):
>         self.itens.append([preco, quantidade])
>
>     def total(self):
>         soma = 0
>         for item in self.itens:
>             soma = soma + item[0] * item[1]
>         if soma > 50:
>             soma = soma - soma * 0.10
>         return round(soma, 2)
>
>     def troco(self, pago):
>         return round(pago - self.total(), 2)
> ```
>
> O `Pedido` guarda uma **lista de itens** (uma matriz) dentro do objeto.

## Erros comuns

- **Esquecer o `self`** como primeiro parâmetro do método: `TypeError ... takes 0 positional arguments but 1 was given`.
- **Esquecer o `self.`** ao guardar ou ler um atributo: o dado some ou dá `NameError`.
- **Criar o objeto sem passar todos os dados**: `Conta(1)` dá `TypeError: Conta.__init__() missing 2 required positional arguments`.
- **Esquecer os parênteses** ao criar o objeto (`ana = Conta`) ou ao chamar o método (`ana.mostrar`): sem eles, nada é criado ou executado.
- **Errar o nome do atributo**: `conta.Saldo` dá `AttributeError: 'Conta' object has no attribute 'Saldo'`. As letras importam.
- **Chamar o método na classe**, e não no objeto (`Conta.sacar(30)`): o método precisa de um objeto.
- **Escrever `__init__` com sublinhados a menos** (`_init_`): o construtor deixa de funcionar.
- **Colocar um método fora da classe**, sem o recuo.
- **Achar que `b = a` copia o objeto**: as duas variáveis apontam para o mesmo.

## Para revisar

> [!question] Perguntas
>
> 1. Qual a diferença entre classe e objeto?
> 2. O que são atributos e métodos?
> 3. O que é o `self`?
> 4. Para que serve o `__init__`?
> 5. Qual a vantagem de ter a regra do saque dentro da conta?
> 6. Qual a diferença entre `conta["saldo"]` e `conta.saldo`?
>
> > [!success]- Respostas
> >
> > 1. A classe é o molde, que descreve como são e o que fazem as coisas de um tipo. O objeto é uma coisa criada a partir da classe, com os seus próprios dados.
> > 2. Atributos são os dados do objeto (como o saldo). Métodos são as ações do objeto (como sacar), escritas como funções dentro da classe.
> > 3. É o próprio objeto. Dentro de um método, `self.saldo` é o saldo do objeto que está sendo usado.
> > 4. É o construtor: roda automaticamente ao criar um objeto, recebendo os dados e guardando-os nos atributos.
> > 5. Os dados e a regra ficam juntos, então quem usa a classe não precisa lembrar de chamar uma função de validação, e os dados só mudam pelos métodos.
> > 6. `conta["saldo"]` lê um valor de um dicionário, pela chave. `conta.saldo` lê o atributo de um objeto.

## Próxima aula

Chegamos à última aula. Na [[uc1.15 - Revisao por pares mostra final e avaliacao|próxima aula]], os grupos **trocam** os mini-bancos para **testar e revisar** o código uns dos outros, cada grupo **apresenta** o seu sistema e cada aluno resolve, individualmente, um problema curto com casos de teste. É a hora de mostrar tudo o que você aprendeu.
