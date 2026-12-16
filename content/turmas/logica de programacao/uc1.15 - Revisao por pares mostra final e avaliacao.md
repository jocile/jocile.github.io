---
title: uc1.15 - Revisão por pares, mostra final e avaliação
date: 2026-12-18
draft: false
tags:
  - logica/aulas/uc1
  - python/revisao
  - mini-banco
  - avaliacao
  - senac
description: "Revisão por pares, mostra final e avaliação do mini-banco: testar o código de outro grupo, apresentar o sistema e resolver um problema individual com testes."
uc: 1
aula: 15
---

> [!abstract] Resumo da aula
> Esta é a **última aula** do curso. Os grupos trocam os mini-bancos para **testar e revisar** o código uns dos outros, recebem a devolutiva, **corrigem** e **apresentam** o sistema em até 5 minutos, justificando os conceitos e as estruturas escolhidos. No fim, cada aluno resolve **individualmente** um problema curto, escrevendo a solução e **testando-a** com casos de teste.

Na [[uc1.14 - Logica da programacao orientada a objetos|Aula 14]], preparamos a mostra final. Hoje é a hora de ver o que o mini-banco aguenta, de melhorá-lo e de mostrar o que você aprendeu em 15 aulas.

## O roteiro

| Etapa | O que acontece | Tempo aproximado |
| --- | --- | --- |
| 1. Revisão por pares | os grupos trocam os mini-bancos e testam o código do outro grupo | 50 min |
| 2. Devolutiva | cada grupo recebe a revisão, discute o que aceita e o que contesta | 30 min |
| 3. Correção | cada grupo corrige o seu mini-banco e roda **todos** os testes de novo | 35 min |
| 4. Mostra final | cada grupo apresenta o sistema (5 min) e responde a perguntas | 5 a 7 min por grupo |
| 5. Problema individual | cada aluno resolve um problema curto, com casos de teste | 45 min |

## 1. Revisão por pares

> [!todo] Trocar e testar
>
> 1. Cada grupo entrega o código do seu mini-banco e a **tabela de casos de teste** a outro grupo.
> 2. O grupo revisor **roda** o programa, usa a tabela e a **lista de verificação de qualidade** da aula 9.
> 3. Cada problema encontrado vai para a **ficha de revisão**.

A ficha de revisão tem uma linha por item testado:

| Item testado | O que foi feito | Esperado | Obtido | Sugestão |
|---|---|---|---|---|
| Cadastro com número repetido | cadastrar a conta `1001` duas vezes | recusar o segundo cadastro | o segundo cadastro entrou | verificar o número antes de cadastrar |

Registre também o que está **bom**: o outro grupo precisa saber o que manter.

### O que testar no mini-banco

> [!info] Roteiro de testes
>
> - **Cadastro**: número repetido, número `0` ou negativo, titular vazio ou só com espaços, saldo inicial negativo.
> - **Busca e listagem**: conta que não existe, listagem sem nenhuma conta.
> - **Transações**: saque maior que o saldo, saque igual ao saldo, valor zero, valor negativo, depósito normal.
> - **Extrato**: as transações recusadas aparecem? Os totais de depósitos e saques estão certos?
> - **Arquivo**: cadastrar, sair, abrir de novo e conferir se as contas voltaram.
> - **Entradas estranhas**: o que acontece se digitar letras onde se espera um número?
> - **Qualidade**: nomes claros, funções com uma tarefa, comentários úteis, números soltos que deveriam ser constantes.

### Como revisar

- **Teste antes de opinar.** Rode o programa: ler o código não basta.
- **Seja específico e reproduzível**: "digitei `1001` duas vezes, esperava recusa e o programa aceitou", e não "o cadastro está ruim".
- **Comece pelo que está bom**, depois diga o que melhorar.
- **Critique o código, não as pessoas.** O objetivo é o programa ficar melhor.
- **Sugira uma saída** sempre que puder.

## 2. Devolutiva

> [!todo] Ler a revisão e decidir
> Cada grupo lê a revisão recebida e classifica cada item em:
>
> - **aceito e vou corrigir**;
> - **quero discutir** (talvez eu não tenha entendido ou o revisor não tenha entendido);
> - **não concordo**, com o motivo.
>
> Depois, a turma conversa em plenária:
>
> 1. Qual foi o erro **mais difícil de achar**?
> 2. Que **decisão de lógica** evitou erros no seu programa?
> 3. Que teste do outro grupo você **não tinha pensado**?

### O que o mini-banco usou

Olhando para trás, o mini-banco juntou praticamente tudo o que vimos no curso:

| Parte do mini-banco | Conceitos usados | Aulas |
| --- | --- | --- |
| Valores e cálculos | variáveis, constantes, tipos, expressões | 2 e 3 |
| Regras do banco | `if`, `elif`, `else` e operadores lógicos | 4 |
| Menu e leitura de dados | `while`, `for`, validação | 5 |
| Várias contas e notas | listas, pesquisa e ordenação | 6 e 7 |
| Organização do código | funções, parâmetros e retorno | 8 e 9 |
| Regras de transação | casos de borda e validações | 10 |
| Dados de cada conta e arquivo | dicionários, registros e arquivo | 11 |
| Extrato | matrizes e laços aninhados | 12 |
| Garantia de qualidade | teste de mesa, depuração e casos de teste | 13 |
| Outra forma de organizar | classes e objetos | 14 |

## 3. Correção

Corrija os problemas aceitos, **um de cada vez**. Depois de cada correção:

1. rode o teste que falhava e confirme que passou;
2. rode **todos** os outros testes, para ver se a correção não quebrou algo;
3. **atualize a tabela de testes** com o esperado e o obtido.

> [!tip] Melhoria possível: entradas que não são números
> Se o programa quebra quando alguém digita letras onde se espera um número (`ValueError`), uma função que pede de novo resolve:
>
> ```python
> def ler_inteiro(pergunta):
>     while True:
>         try:
>             return int(input(pergunta))
>         except ValueError:
>             print("Digite um número inteiro.")
> ```
>
> O `try` tenta converter; se der `ValueError`, o `except` mostra o aviso e o laço pede de novo. Só faça melhorias se der tempo de **testar** tudo de novo.

## 4. Mostra final

Cada grupo tem **5 minutos**, seguidos de perguntas. Roteiro sugerido:

| Tempo | O que mostrar |
| --- | --- |
| 1 min | o que o mini-banco faz e como está organizado |
| 2 min | uma **demonstração** ao vivo: um caso normal e um inválido |
| 1 min | **duas decisões de lógica** e por que foram tomadas |
| 1 min | a tabela de testes e **um defeito** que o grupo achou e corrigiu |

### Justificar as escolhas

Parte do que se avalia é **explicar por que** cada conceito foi usado. Para os principais conceitos do seu sistema, prepare uma linha como esta:

| Conceito | Onde foi usado | Por que essa escolha |
| --- | --- | --- |
| dicionário | os dados de cada conta | guarda número, titular e saldo **juntos**, sem listas paralelas que podem desalinhar |
| função | `pode_aplicar` | a regra do saque fica em **um lugar**, e mudá-la não exige mexer em várias partes |
| matriz | o extrato | cada linha é uma movimentação, e cada coluna é um dado da tabela |
| laço `while True` | o menu | o programa precisa repetir até o usuário escolher sair |

> [!tip] Não leia o código linha por linha
> Mostre o programa **funcionando** e explique as **decisões**. Quem assiste quer entender o raciocínio, e não ouvir o código inteiro.

## 5. Problema individual

Neste momento, você trabalha **sozinho**. O docente escolhe um problema curto, e você deve:

1. ler o enunciado e definir o **nome**, os **parâmetros** e o **retorno** da função;
2. escrever os **casos de teste antes** do código: um **normal**, um **de borda**, um **inválido** e um **vazio** ou zero;
3. implementar a função;
4. **rodar os testes** (use `conferir`) e corrigir o que falhar;
5. registrar os resultados em uma tabela de **esperado** e **obtido**.

### Treine com estes problemas

> [!todo] Treino 1: acima da média
> Escreva `acima_da_media(notas)`, que devolve uma **lista** com as notas **maiores** que a média da lista.
>
> | Entrada | Esperado |
> | --- | --- |
> | `[7, 5, 9]` | `[9]` |
> | `[5, 5, 5]` | `[]` |
> | `[6, 8]` | `[8]` |
> | `[10]` | `[]` |
> | `[]` | `[]` |

> [!todo] Treino 2: todas as posições
> Escreva `buscar_todas(lista, valor)`, que devolve uma lista com os **índices de todas** as ocorrências do valor, ou `[]` se não houver.
>
> | Lista | Valor | Esperado |
> | --- | --- | --- |
> | `[3, 1, 3, 2, 3]` | `3` | `[0, 2, 4]` |
> | `["a", "b", "a"]` | `"a"` | `[0, 2]` |
> | `[1, 2]` | `5` | `[]` |
> | `[]` | `1` | `[]` |

> [!todo] Treino 3: vender do estoque
> Escreva `vender(estoque, produto, quantidade)`, em que `estoque` é um **dicionário** (`{"cimento": 40}`). A função devolve `True` e **diminui** o estoque se o produto existe, a quantidade é positiva e há estoque suficiente. Caso contrário, devolve `False` e **não altera** o estoque.
>
> | Chamada | Esperado | Estoque de cimento depois |
> | --- | --- | --- |
> | `vender(e, "cimento", 10)` | `True` | `30` |
> | `vender(e, "cimento", 30)` | `True` | `0` |
> | `vender(e, "cimento", 1)` | `False` | `0` |
> | `vender(e, "tijolo", 1)` | `False` | `0` |
> | `vender(e, "cimento", 0)` | `False` | `0` |
>
> (Cada chamada usa o resultado da anterior. Comece com `e = {"cimento": 40}`.)

> [!todo] Treino 4: total por coluna
> Escreva `total_por_coluna(matriz)`, que devolve uma **lista** com a soma de cada coluna.
>
> | Matriz | Esperado |
> | --- | --- |
> | `[[1, 2], [3, 4]]` | `[4, 6]` |
> | `[[1, 2, 3]]` | `[1, 2, 3]` |
> | `[[5]]` | `[5]` |
> | `[]` | `[]` |

> [!success]- Soluções dos quatro treinos
> **Treino 1:**
>
> ```python
> def acima_da_media(notas):
>     if len(notas) == 0:
>         return []
>     media = sum(notas) / len(notas)
>     resultado = []
>     for nota in notas:
>         if nota > media:
>             resultado.append(nota)
>     return resultado
> ```
>
> **Treino 2:**
>
> ```python
> def buscar_todas(lista, valor):
>     posicoes = []
>     for i in range(len(lista)):
>         if lista[i] == valor:
>             posicoes.append(i)
>     return posicoes
> ```
>
> **Treino 3:**
>
> ```python
> def vender(estoque, produto, quantidade):
>     if produto not in estoque or quantidade <= 0:
>         return False
>     if quantidade > estoque[produto]:
>         return False
>     estoque[produto] = estoque[produto] - quantidade
>     return True
> ```
>
> **Treino 4:**
>
> ```python
> def total_por_coluna(matriz):
>     if len(matriz) == 0:
>         return []
>     totais = []
>     for j in range(len(matriz[0])):
>         soma = 0
>         for i in range(len(matriz)):
>             soma = soma + matriz[i][j]
>         totais.append(soma)
>     return totais
> ```
>
> **Os testes com `conferir`:**
>
> ```python
> def conferir(obtido, esperado):
>     if obtido == esperado:
>         print("OK")
>     else:
>         print("ERRO: obtido", obtido, "esperado", esperado)
>
> conferir(acima_da_media([7, 5, 9]), [9])
> conferir(acima_da_media([5, 5, 5]), [])
> conferir(acima_da_media([6, 8]), [8])
> conferir(acima_da_media([10]), [])
> conferir(acima_da_media([]), [])
>
> conferir(buscar_todas([3, 1, 3, 2, 3], 3), [0, 2, 4])
> conferir(buscar_todas(["a", "b", "a"], "a"), [0, 2])
> conferir(buscar_todas([1, 2], 5), [])
> conferir(buscar_todas([], 1), [])
>
> e = {"cimento": 40}
> conferir(vender(e, "cimento", 10), True)
> conferir(e["cimento"], 30)
> conferir(vender(e, "cimento", 30), True)
> conferir(e["cimento"], 0)
> conferir(vender(e, "cimento", 1), False)
> conferir(vender(e, "tijolo", 1), False)
> conferir(vender(e, "cimento", 0), False)
> conferir(e["cimento"], 0)
>
> conferir(total_por_coluna([[1, 2], [3, 4]]), [4, 6])
> conferir(total_por_coluna([[1, 2, 3]]), [1, 2, 3])
> conferir(total_por_coluna([[5]]), [5])
> conferir(total_por_coluna([]), [])
> ```
>
> Se as funções estiverem certas, todas as linhas mostram `OK`.

## Como será a avaliação

A avaliação desta unidade curricular olha para os **quatro indicadores** do curso. Para cada um, você é considerado **Atendido** (A) ou **Não atendido** (NA) ao final. O que se espera em cada um:

| Indicador | Atendido quando... | Onde aparece |
| --- | --- | --- |
| **1.** Seleciona conceitos da lógica de programação, conforme o cenário | você escolhe e **justifica** os conceitos (tipos, variáveis, estruturas) adequados ao problema | a justificativa na mostra e a escolha da solução no problema individual |
| **2.** Utiliza estruturas de controle pertinentes | usa sequência, seleção e repetição de forma pertinente, com as condições na ordem certa e uma condição de parada, e o programa dá o resultado esperado nos casos testados | o mini-banco e o problema individual |
| **3.** Desenvolve vetores e matrizes | escolhe a estrutura certa (lista, dicionário ou matriz), percorre, pesquisa e ordena os dados corretamente | o mini-banco e o problema individual |
| **4.** Testa os algoritmos desenvolvidos | cria casos de teste (inclusive de borda), executa, encontra os erros, corrige e **registra** | a tabela de testes, a revisão e o problema individual |

Para ter a menção **Desenvolvida** (D) na unidade curricular, é preciso atender a **todos** os indicadores e ter **frequência mínima de 75%**. Se algum indicador não for atendido, há **recuperação imediata**, por meio de uma situação-problema, de um estudo dirigido ou de outra atividade que ajude a desenvolver a competência.

## Autoavaliação

> [!todo] Antes de terminar, responda para você mesmo
>
> 1. Qual conceito do curso eu consigo **explicar a um colega** sem consultar nada?
> 2. Qual conceito ainda me **trava**? O que posso fazer para praticá-lo?
> 3. Qual foi o **erro mais instrutivo** que eu cometi (ou achei) no curso?
> 4. O que eu faria **diferente** se começasse o mini-banco hoje?
> 5. Que problema do **meu dia a dia** eu gostaria de resolver com um programa?

## Erros comuns na revisão e na mostra

- **Revisar sem rodar o programa**, apenas lendo o código.
- **Dizer só o que está errado**, sem apontar o que está bom e sem sugerir saídas.
- **Comentários vagos**, como "está confuso", sem um caso que mostre o problema.
- **Corrigir e não rodar todos os testes de novo**, deixando uma correção quebrar outra parte.
- **Atualizar a tabela só com os testes que passaram.** A tabela mostra o caminho da correção.
- **Apresentar lendo o código linha por linha**, em vez de demonstrar e explicar as decisões.
- **Passar do tempo** por não ensaiar. Ensaiem a apresentação uma vez.
- **No problema individual, começar pelo código**, em vez dos casos de teste.
- **Deixar `print` de depuração** ou `breakpoint()` no código final.

## Para revisar o curso

> [!question] Perguntas
>
> 1. Dê um exemplo de cada estrutura de controle: sequencial, de seleção e de repetição.
> 2. Quando usar uma lista, um dicionário e uma matriz?
> 3. Por que dividir um programa em funções?
> 4. Quais são os três tipos de erro e qual é o mais difícil de achar?
> 5. O que é um caso de borda? Dê um exemplo do mini-banco.
> 6. Qual a ideia central da programação orientada a objetos?
>
> > [!success]- Respostas
> >
> > 1. **Sequencial**: os comandos executam um depois do outro (ler, calcular, mostrar). **Seleção**: `if` escolhe um caminho (aplicar ou não o desconto). **Repetição**: `while` ou `for` repete um trecho (ler a nota de cada aluno).
> > 2. **Lista**: vários valores do mesmo tipo e papel (as notas). **Dicionário**: os campos de um item, com nome (os dados de uma conta). **Matriz**: uma tabela de linhas e colunas (o extrato).
> > 3. Para dar nome a uma tarefa, escrever o código uma vez, reutilizá-lo, mudar uma regra em um só lugar e testar cada parte separadamente.
> > 4. Sintaxe, execução e lógica. O de lógica é o mais difícil, porque o programa roda e dá resposta errada, sem aviso.
> > 5. É um caso no limite de uma regra. Por exemplo, sacar exatamente o saldo da conta.
> > 6. Juntar os dados e as ações de uma mesma coisa em um só lugar, a classe, para criar objetos independentes.

## Próximos passos

Você concluiu o curso de Lógica de Programação. A lógica que você praticou vale para **qualquer linguagem**. Para continuar:

- **Pratique com projetos pequenos** do seu interesse: uma agenda, um controle de gastos, um jogo de adivinhação, um conversor de unidades.
- **Reaproveite o mini-banco**: acrescente transferência entre contas, limite de saque ou uma senha por conta.
- **Aprofunde a POO**: herança e polimorfismo, que não vimos.
- **Aprenda a tratar erros** com `try` e `except` e a trabalhar com arquivos em outros formatos, como o CSV.
- **Guarde seus códigos** em um lugar organizado e continue escrevendo **casos de teste**: quem testa programa erra menos e aprende mais rápido.
