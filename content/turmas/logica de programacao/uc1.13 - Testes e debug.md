---
title: uc1.13 - Testes e debug
date: 2026-12-16
draft: false
tags:
  - logica/aulas/uc1
  - python/testes
  - depuracao
  - senac
description: "Testes e debug em Python: tipos de erro, leitura de mensagens, teste de mesa, depuração e o caso Ariane 5, com programas de defeitos escondidos para corrigir."
uc: 1
aula: 13
---

> [!abstract] Resumo da aula
> Nesta aula, a turma vira **caçadora de erros**. Corrigimos um programa com três defeitos escondidos, de tipos diferentes, aprendemos a ler as mensagens de erro do Python, a usar o teste de mesa e a depuração, e conhecemos o caso real do foguete Ariane 5, em que um erro de software teve consequências enormes. Depois montamos uma **tabela de casos de teste** para uma função do mini-banco e corrigimos o que falhar.

Na [[uc1.12 - Matrizes e tabelas extrato de transacoes|Aula 12]], terminamos o mini-banco. Mas rodar sem dar erro não quer dizer que **está certo**. Hoje começamos a etapa de **testar** e **corrigir**, que vai até a mostra final.

## Caça aos três erros

O programa abaixo deveria ler a quantidade de alunos e as notas, e mostrar a **média** e quantos alunos têm **nota 7 ou mais**. Ele tem **três erros escondidos**, de naturezas diferentes.

```python
quantidade = int(input("Quantos alunos? "))
soma = 0
aprovados = 0
contador = 1
while contador <= quantidade
    nota = float(input("Nota: "))
    soma = soma + nota
    if nota > 7:
        aprovados = aprovados + 1
print("Média:", soma / quantidade)
print("Aprovados:", aprovados)
```

> [!todo] Em duplas
> Tentem fazer o programa funcionar. **Anotem** como acharam cada erro: o que o Python mostrou (ou não mostrou), qual teste fizeram e como corrigiram. Teste com 3 alunos e as notas `7.0`, `5.0` e `9.0`: a média esperada é `7.0`, com `2` aprovados.

> [!success]- Os três erros
> **1. Erro de sintaxe.** Falta o `:` no fim do `while`. O Python nem começa a executar e aponta a linha: `SyntaxError: expected ':'`.
>
> **2. Laço infinito.** O `contador` nunca é incrementado, então a condição `contador <= quantidade` nunca fica falsa. O programa fica parado pedindo notas **sem nenhuma mensagem de erro**. (No Colab, pare a execução pelo botão da célula.) A correção é acrescentar `contador = contador + 1` dentro do laço.
>
> **3. Erro de lógica.** O programa roda e mostra um resultado, mas a regra "7 ou mais" foi escrita como `nota > 7`, e a nota `7.0` não conta. Com `7.0`, `5.0` e `9.0`, o programa mostra `1` aprovado, em vez de `2`. Nenhuma mensagem avisa: só um **teste com o valor do limite** revela.
>
> **Versão corrigida:**
>
> ```python
> quantidade = int(input("Quantos alunos? "))
> soma = 0
> aprovados = 0
> contador = 1
> while contador <= quantidade:
>     nota = float(input("Nota: "))
>     soma = soma + nota
>     if nota >= 7:
>         aprovados = aprovados + 1
>     contador = contador + 1
> print("Média:", soma / quantidade)
> print("Aprovados:", aprovados)
> ```

## Tipos de erro

| Tipo | Quando aparece | Como o Python avisa | Como achar |
| --- | --- | --- | --- |
| **Sintaxe** | antes de executar | `SyntaxError` e a linha do problema | ler a mensagem e olhar a linha (e a anterior) |
| **Execução** (exceção) | durante a execução | o programa **para** com uma mensagem, como `ZeroDivisionError`, `ValueError`, `IndexError`, `KeyError`, `TypeError` ou `NameError` | ler a mensagem, a linha e reproduzir o erro |
| **Lógica** | o programa **roda** e dá resposta errada | nenhum aviso | **testar** com casos escolhidos e comparar com o esperado |

O erro de lógica é o mais perigoso, justamente porque o programa parece funcionar.

### Ler a mensagem de erro

A mensagem de erro é a melhor pista que o Python dá. Leia de **baixo para cima**: a última linha diz o **tipo** e o **motivo** do erro, e as de cima dizem **onde** ele aconteceu. Um exemplo:

```text
Traceback (most recent call last):
  File "erro.py", line 3, in <module>
    media = soma / quantidade
            ~~~~~^~~~~~~~~~~
ZeroDivisionError: division by zero
```

- A última linha: `ZeroDivisionError: division by zero` (divisão por zero).
- A linha 3 do arquivo e o trecho `media = soma / quantidade` mostram **onde**.
- A pergunta que sobra é **por que** `quantidade` vale zero. Isso o programador precisa descobrir.

> [!tip] Cada erro tem uma pista
> `NameError`: um nome que não existe (escrita errada ou variável não criada). `TypeError`: operação com tipos que não combinam (somar texto e número). `IndexError`: índice fora da lista. `KeyError`: chave que não existe no dicionário. `ValueError`: valor que não pode ser convertido (`int("abc")`).

## Teste de mesa para achar o erro

O teste de mesa, que já usamos, acompanha o valor das variáveis linha a linha. Ele **mostra** o laço infinito do programa da caça. Com `quantidade = 2`, o `contador` fica em `1` para sempre:

| Volta | `contador` | `contador <= quantidade` | O que acontece |
| --- | --- | --- | --- |
| 1 | 1 | verdadeiro | lê uma nota |
| 2 | 1 | verdadeiro | lê outra nota |
| 3 | 1 | verdadeiro | lê **mais uma** nota |
| ... | 1 | verdadeiro | nunca termina |

Repare: a tabela mostra que o `contador` **nunca muda**, e a causa do erro fica evidente.

## Depurar: como achar a causa

Achar o erro é investigar. Algumas técnicas, da mais simples para a mais completa:

1. **Reproduzir** o erro com um caso pequeno e conhecido (3 alunos, em vez de 30).
2. **Mostrar os valores** no meio do programa, com `print` de depuração:

   ```python
   print("contador =", contador, "| nota =", nota, "| soma =", soma)
   ```

   Depois de achar o erro, **apague** esses `print`.
3. **Isolar** a parte suspeita: teste a função sozinha, com casos de teste, antes de olhar o programa inteiro.
4. **Usar o depurador**, que executa o programa **passo a passo** e deixa consultar as variáveis a qualquer momento.

### O depurador do Python

O depurador do Python se chama `pdb`. Para usá-lo, escreva `breakpoint()` no ponto onde quer **parar** a execução:

```python
notas = [7.0, 5.0, 9.0]
soma = 0
for nota in notas:
    soma = soma + nota
media = soma / len(notas)
breakpoint()
print("Média:", media)
```

Ao chegar nessa linha, o programa para e mostra o prompt `(Pdb)`. Os comandos mais úteis:

| Comando | O que faz |
| --- | --- |
| `p variavel` | mostra o valor da variável (por exemplo, `p soma`) |
| `n` | executa a **próxima linha** |
| `c` | **continua** a execução até o fim ou até o próximo `breakpoint()` |
| `q` | **sai** do depurador |

Neste exemplo, `p soma` mostra `21.0` e `p media` mostra `7.0`. Remova o `breakpoint()` quando terminar.

> [!info] Depuradores nas outras ferramentas
> Os depuradores existem em todas as linguagens e ferramentas de programação. Em editores como o VS Code, em vez de escrever `breakpoint()`, você clica ao lado da linha para marcar o ponto de parada e vê as variáveis em uma janela. A ideia é a mesma: parar o programa, olhar os valores e avançar passo a passo. O `pdb` pode se comportar de forma um pouco diferente no Colab; teste no seu ambiente.

## Um caso real: o Ariane 5

Em **4 de junho de 1996**, o primeiro voo do foguete europeu **Ariane 5** terminou cerca de **40 segundos** depois da decolagem: ele saiu da trajetória, se partiu e explodiu. Uma comissão de inquérito investigou e identificou a causa técnica: um **erro de software** no sistema de referência inercial, o computador que dá ao foguete a noção de sua posição e inclinação.

O que aconteceu, em resumo:

- O programa convertia um número **real** (64 bits) em um número **inteiro** de 16 bits, que só guarda valores de **-32768 a 32767**.
- No Ariane 5, o valor convertido era **maior** do que um inteiro de 16 bits comporta, e a conversão falhou.
- Essa conversão **não estava protegida**, ou seja, o programa não verificava antes se o valor cabia nem tratava o problema. O computador do sistema parou, e o foguete perdeu a orientação.
- Grande parte desse software foi **reaproveitada do Ariane 4**, um foguete menor, em que os valores eram menores e o erro não aparecia.

> [!question] Para discutir
>
> 1. Que **caso de borda** ninguém testou?
> 2. Reaproveitar um código que funciona em um sistema é seguro em outro? O que precisa ser **testado de novo**?
> 3. Que relação isso tem com a **validação de entradas** que fizemos no caixa e no mini-banco?

> [!success]- Ideias para a conversa
>
> 1. O valor **acima do limite** do inteiro de 16 bits, que não ocorria no Ariane 4.
> 2. Não. Os valores do novo contexto podem ser outros, e o código deve ser testado com dados **reais do novo sistema**, incluindo os extremos.
> 3. É a mesma ideia: antes de usar um valor, conferir se ele está na **faixa** que o código aguenta (como recusar saque maior que o saldo) e decidir o que fazer quando não está.

Veja o vídeo ["A história não contada do desastre do Ariane 5"](https://www.youtube.com/watch?v=fybymNqbzLg) e a [página sobre o caso](https://www-users.cse.umn.edu/~arnold/disasters/ariane.html), que reúne trechos do relatório da comissão de inquérito.

Em Python, os números inteiros não têm esse limite de 16 bits, mas o princípio vale: **conferir a faixa de valores** antes de usá-los. Por exemplo:

```python
def converter_para_16_bits(valor):
    if valor < -32768 or valor > 32767:
        return None
    return int(valor)

print(converter_para_16_bits(1500.7))
print(converter_para_16_bits(40000.0))
```

A saída é `1500` e `None`. Quem chama a função precisa **tratar** o `None`, e não ignorá-lo.

## Bons casos de teste

Um bom conjunto de testes cobre quatro tipos de caso:

| Tipo | O que é | Exemplo para um saque |
| --- | --- | --- |
| **Normal** | o uso esperado | saldo 100, saque 30 |
| **De borda** | no limite de uma regra | saldo 100, saque 100 |
| **Inválido** | o que a regra recusa | saldo 100, saque -50 |
| **Vazio ou zero** | a ausência de dados ou o valor mínimo | saldo 0, saque 1; saque 0 |

Registre cada teste em uma tabela com **entrada**, **esperado** e **obtido**, e use a função `conferir` da aula 9. Quando um teste falha, **corrija e rode todos os testes de novo**: uma correção pode quebrar o que já funcionava.

## Pratique no Colab: a função de saque

O mini-banco de um grupo tem esta função para sacar dinheiro. Ela deveria devolver o **novo saldo**, ou `None` se o saque for **recusado** (valor maior que o saldo, zero ou negativo):

```python
def sacar(saldo, valor):
    if valor > saldo:
        return saldo
    saldo = saldo - valor
    return saldo
```

> [!todo] Nível 1: a tabela de testes
> Monte uma tabela com os casos de teste da função `sacar`: **normal**, **de borda**, **inválido** e **zero**. Preencha a coluna **esperado** **antes** de rodar. Depois rode e preencha o **obtido**. Marque os casos que falharam.

| Caso | Saldo | Valor | Esperado | Obtido |
| --- | --- | --- | --- | --- |
| Normal | 100 | 30 | `70` | |
| Borda: saque igual ao saldo | 100 | 100 | `0` | |
| Saque maior que o saldo | 100 | 101 | `None` | |
| Valor zero | 100 | 0 | `None` | |
| Valor negativo | 100 | -50 | `None` | |
| Saldo zero | 0 | 1 | `None` | |
| Decimais | 100.5 | 0.5 | `100.0` | |

> [!todo] Nível 2: teste de mesa e correção
> Escolha **um** dos casos que falharam e faça o **teste de mesa** da função. Depois corrija a função e rode **todos** os testes de novo, com `conferir`.

> [!success]- Os casos que falham e a correção
> A função original **passa** nos casos normal, de borda e decimais, e **falha** em quatro casos: no saque maior que o saldo e no saldo zero ela devolve o saldo em vez de `None`, e com valor zero ou negativo ela aceita o saque (o saque de `-50` **aumenta** o saldo para `150`).
>
> **Versão corrigida:**
>
> ```python
> def sacar(saldo, valor):
>     if valor <= 0:
>         return None
>     if valor > saldo:
>         return None
>     return saldo - valor
> ```
>
> **Testes:**
>
> ```python
> def conferir(obtido, esperado):
>     if obtido == esperado:
>         print("OK")
>     else:
>         print("ERRO: obtido", obtido, "esperado", esperado)
>
> conferir(sacar(100, 30), 70)
> conferir(sacar(100, 100), 0)
> conferir(sacar(100, 101), None)
> conferir(sacar(100, 0), None)
> conferir(sacar(100, -50), None)
> conferir(sacar(0, 1), None)
> conferir(sacar(100.5, 0.5), 100.0)
> ```
>
> Se a função estiver certa, todas as linhas mostram `OK`.

> [!todo] Nível 3: testar o mini-banco do seu grupo
> Escreva casos de teste (normais, de borda, inválidos e vazios) para a função `calcular_saldo` e para o cadastro de contas do **seu** mini-banco, rode-os e registre os resultados. Corrija os defeitos que encontrar. Na aula 15, **outro grupo** vai testar e revisar o seu código.

## Banco de bugs

Cada programa abaixo tem **um defeito**, e todos vieram de exercícios clássicos. **Antes** de olhar a resposta, descubra qual é o defeito: rode com as entradas sugeridas e compare com o **esperado**.

> [!todo] Bug A: a média que lê só metade
> O programa deveria ler 6 números e mostrar a média.
>
> ```python
> soma = 0
> contador = 1
> while contador <= 6:
>     numero = float(input("Número: "))
>     soma = soma + numero
>     contador = contador + 1
>     contador = contador + 1
> print("Média:", soma / 6)
> ```
>
> Digite `6`, `6`, `6`, `6`, `6` e `6`. Esperado: média `6.0`.

> [!todo] Bug B: o volume da esfera
> O programa deveria mostrar o volume de uma esfera, `4/3 · π · R³`.
>
> ```python
> PI = 3.14159
> raio = float(input("Raio: "))
> volume = 3 * PI * raio ** 3 / 4
> print("Volume:", round(volume, 2))
> ```
>
> Com o raio `3`, o esperado é `113.1`.

> [!todo] Bug C: contar João e Maria
> O programa deveria contar quantas vezes os nomes `João` e `Maria` foram digitados, **ignorando maiúsculas e minúsculas**.
>
> ```python
> joao = 0
> maria = 0
> for i in range(4):
>     nome = input("Nome: ")
>     if nome == "joao":
>         joao = joao + 1
>     if nome == "maria":
>         maria = maria + 1
> print("João:", joao, "| Maria:", maria)
> ```
>
> Digite `João`, `maria`, `JOÃO` e `Maria`. Esperado: `João: 2 | Maria: 2`.

> [!todo] Bug D: a frase "MENINA BONITA"
> O programa deveria dizer se as duas palavras digitadas formam a frase `MENINA BONITA`, ignorando maiúsculas e minúsculas.
>
> ```python
> a = input("Primeira palavra: ")
> b = input("Segunda palavra: ")
> if a + b == "MENINA BONITA":
>     print("Forma a frase")
> else:
>     print("Não forma")
> ```
>
> Digite `MENINA` e `BONITA`. Esperado: `Forma a frase`.

> [!todo] Bug E: a busca que se confunde com o índice 0
> O programa deveria mostrar o índice do nome procurado, ou `Não encontrado`.
>
> ```python
> nomes = ["Ana", "Bia", "Caio"]
> procurado = input("Nome: ")
> posicao = 0
> for i in range(len(nomes)):
>     if nomes[i] == procurado:
>         posicao = i
> if posicao == 0:
>     print("Não encontrado")
> else:
>     print("Índice", posicao)
> ```
>
> Procure `Ana` (esperado: `Índice 0`), `Caio` (esperado: `Índice 2`) e `Zeca` (esperado: `Não encontrado`).

> [!success]- Respostas do banco de bugs
> **A.** O contador é incrementado **duas vezes** por volta (`1, 3, 5`), então o laço só dá 3 voltas, mas divide por 6. O programa pede só 3 números. Correção: tirar um dos `contador = contador + 1`. O erro de lógica aparece no número de números pedidos.
>
> **B.** A fórmula está **invertida**: `3 · π · R³ / 4` em vez de `4 · π · R³ / 3`. Com o raio `3`, o programa mostra `63.62`. O programa **roda sem erro**, e só um teste com resultado conhecido revela. Correção: `volume = 4 / 3 * PI * raio ** 3`.
>
> **C.** A comparação diferencia **maiúsculas e minúsculas** e o texto `"joao"` não tem o acento de `João`. O programa mostra `João: 0 | Maria: 1`. Correção: comparar `nome.lower()` com `"joão"` e `"maria"`.
>
> **D.** Falta o **espaço** entre as palavras: `a + b` dá `MENINABONITA`. Correção: `(a.strip() + " " + b.strip()).upper() == "MENINA BONITA"`.
>
> **E.** O `0` é usado para "não encontrado", mas `0` também é o **índice** de `Ana`. O programa diz `Não encontrado` para `Ana`. Correção: começar com `posicao = -1` e testar `if posicao == -1`.

## Erros comuns ao depurar

- **Mudar várias coisas de uma vez**: se o programa passa a funcionar, você não sabe qual mudança resolveu. Mude **uma coisa** e teste de novo.
- **Ignorar a mensagem de erro**: ela diz o tipo e a linha do problema. Leia com calma.
- **Corrigir o sintoma e não a causa**: consertar o resultado de um caso sem entender por que errou deixa o defeito esperando o próximo caso.
- **Testar só com o caso que funciona**: bugs moram nos limites e nos casos inválidos.
- **Achar que "rodou sem erro" é "está certo"**: erros de lógica não dão aviso.
- **Esquecer de rodar todos os testes depois de corrigir**: uma correção pode quebrar outro caso.
- **Deixar os `print` de depuração e o `breakpoint()` no código final.**
- **Culpar o computador**: quase sempre o defeito está no nosso código, e achar a causa é parte do trabalho.

## Para revisar

> [!question] Perguntas
>
> 1. Quais são os três tipos de erro? Qual é o mais difícil de achar, e por quê?
> 2. Como se lê uma mensagem de erro do Python?
> 3. Para que servem o teste de mesa e o `print` de depuração?
> 4. O que faz o `breakpoint()`? Cite dois comandos do `pdb`.
> 5. Qual foi a causa técnica da falha do Ariane 5? O que poderia ter evitado?
> 6. Quais são os quatro tipos de caso de teste?
>
> > [!success]- Respostas
> >
> > 1. Sintaxe, execução (exceção) e lógica. O de lógica é o mais difícil, porque o programa roda e dá uma resposta errada, sem nenhum aviso.
> > 2. De baixo para cima: a última linha diz o tipo e o motivo do erro, e as linhas de cima dizem o arquivo e a linha onde aconteceu.
> > 3. O teste de mesa acompanha, no papel, o valor das variáveis a cada linha. O `print` de depuração mostra esses valores durante a execução. Os dois ajudam a ver onde o programa deixa de fazer o que esperávamos.
> > 4. Para o programa naquele ponto e abre o depurador. Por exemplo, `p variavel` mostra um valor e `n` executa a próxima linha (também `c` continua e `q` sai).
> > 5. A conversão de um número real de 64 bits para um inteiro de 16 bits, com um valor grande demais e sem proteção. Teria ajudado verificar a faixa dos valores, tratar o problema e testar o software reaproveitado com os dados do novo foguete.
> > 6. Normal, de borda, inválido e vazio (ou zero).

## Próxima aula

Você agora sabe testar, achar e corrigir defeitos. Na [[uc1.14 - Logica da programacao orientada a objetos|próxima aula]], vamos conhecer uma nova forma de organizar programas, a **programação orientada a objetos**, em que os dados de uma conta e as ações sobre eles (depositar, sacar) ficam juntos em uma **classe**.
