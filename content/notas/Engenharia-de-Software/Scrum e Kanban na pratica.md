---
title: "Scrum e Kanban na prática"
date: 2026-12-28
draft: false
tags:
  - engenharia-de-software/metodos-ageis
  - scrum
  - kanban
description: "Uma semana de Scrum no projeto mini-banco, os papéis e eventos conferidos no guia oficial e como escolher entre Scrum e Kanban."
Parent: "[[Análise Arquitetura e Engenharia]]"
Friend: "[[Spec Driven Development]]"
Child: "[[projetos/agentes/index]]"
---

> [!abstract] Resumo
> O **Scrum** trabalha por ciclos com uma meta. O **Kanban** cuida de um fluxo que não para. Vamos acompanhar uma semana de Scrum e depois escolher entre os dois.

## Uma semana no mini-banco

Uma equipe de cinco pessoas cuida do **mini-banco**, um sistema de contas. A meta da semana é: **o cliente consegue emitir o extrato.**

```mermaid
timeline TD
    accTitle: Uma sprint de uma semana no mini-banco
    accDescr: Na segunda a equipe define a meta e escolhe as tarefas. Todo dia ajusta o plano. Na sexta mostra o extrato funcionando a quem usa o sistema e, por último, escolhe uma melhoria para a semana seguinte.
    title Sprint do extrato
    section Sprint Planning
        Segunda : A equipe define a meta e escolhe 4 tarefas
    section Daily Scrum
        Todo dia : Em até 15 minutos, ajusta o plano do dia
    section Sprint Review
        Sexta : O atendente usa o extrato e pede um filtro por data
    section Sprint Retrospective
        Sexta, no fim : A equipe decide testar mais cedo
```

O filtro por data não entra correndo na sexta. Ele vai para a lista do produto e **disputa lugar** nas próximas semanas.

> [!info] Scrum
> Um jeito leve de resolver problemas complexos em ciclos curtos: planejar, fazer, mostrar e ajustar. Cada ciclo é uma **sprint**, de no máximo um mês.

## Quem faz o quê

| Papel | Responde por | No mini-banco |
| --- | --- | --- |
| **Product Owner** | o valor do produto e a ordem da lista | põe o extrato antes do filtro |
| **Developers** | o plano da sprint e a qualidade do que entregam | programam e testam o extrato |
| **Scrum Master** | o Scrum funcionar e a equipe melhorar | ajuda a resolver o acesso ao banco de dados |

O Product Owner é **uma pessoa**, não um comitê. A equipe toda costuma ter até 10 pessoas.

> [!example]- Quanto dura cada evento
> Os limites valem para uma sprint de **um mês**. Em sprints menores, os três eventos longos costumam ser mais curtos.
>
> | Evento | Pergunta | Tempo máximo |
> | --- | --- | ---: |
> | **Sprint Planning** | por que esta sprint vale a pena, o que fazer e como? | 8 horas |
> | **Daily Scrum** | estamos no caminho da meta? | 15 minutos |
> | **Sprint Review** | o que mudou, e o que fazer a seguir? | 4 horas |
> | **Sprint Retrospective** | como trabalhar melhor? | 3 horas |
>
> A **sprint** é o quinto evento: os outros quatro acontecem dentro dela.

> [!example]- As três listas e a promessa de cada uma
> O guia chama as listas de **artefatos**, e a promessa, de **compromisso**.
>
> | Artefato | O que é | Compromisso |
> | --- | --- | --- |
> | **Product Backlog** | tudo o que pode melhorar o produto, em ordem | Meta do Produto |
> | **Sprint Backlog** | a meta, os itens e o plano da sprint | Meta da Sprint |
> | **Incremento** | o que já funciona | Definição de Pronto |
>
> A **Definição de Pronto** diz a qualidade mínima. No mini-banco: testado, revisado por um colega e rodando no computador do atendente.

## Scrum ou Kanban?

No **Kanban** não há sprint. A equipe desenha o fluxo num quadro, **limita quantos itens ficam em andamento** e só puxa outro quando abre vaga.

| | Scrum | Kanban |
| --- | --- | --- |
| **Ritmo** | ciclos de tamanho fixo | fluxo contínuo |
| **Foco** | uma meta por sprint | terminar antes de começar |
| **Papéis e reuniões** | três papéis e cinco eventos | o guia não define |
| **Mudança no meio** | só se não ameaçar a meta | entra quando abre vaga |
| **Exemplo** | criar o extrato | corrigir erros que chegam todo dia |

As perguntas abaixo são uma regra prática nossa, não dos guias:

```mermaid
flowchart TD
    accTitle: Como escolher entre Scrum e Kanban
    accDescr: Se o trabalho não cabe em uma meta por ciclo, use Kanban. Se cabe, mas falta equipe ou alguém para avaliar o resultado, use Kanban com uma meta por semana. Se há as duas coisas, use Scrum.
    A{"O trabalho cabe em<br>uma meta por ciclo?"}
    A -->|Não| K["Kanban"]
    A -->|Sim| B{"Há equipe e alguém<br>para avaliar o resultado?"}
    B -->|Sim| S["Scrum"]
    B -->|Não| M["Kanban com uma<br>meta por semana"]
```

> [!warning] Quando o Scrum não é a melhor escolha
> - **Pedidos urgentes todo dia:** a meta da sprint não sobrevive até quarta-feira.
> - **Tarefa simples e repetida:** já se sabe o que fazer, e as reuniões só pesam.
> - **Ninguém vê o resultado:** sem Sprint Review de verdade, sobra só a reunião.

## Scrum enxuto ainda é Scrum?

**Pelo guia, não.** Dá para usar só algumas partes, mas o resultado deixa de ser Scrum. Uso uma versão assim com [[projetos/agentes/index|agentes de IA]]:

| No guia | Na minha versão |
| --- | --- |
| os Developers são pessoas | os Developers são agentes de IA |
| o Scrum Master ajuda a equipe a melhorar | eu acumulo esse papel com o de Product Owner |
| a Daily é dos Developers, sempre no mesmo horário e local | começa quando digo "bom dia" ao assistente, e eu escolho as tarefas |

> [!tip] O que se perde
> Agentes não discordam de mim como uma equipe faria, e ninguém cobra o meu lado. Numa entrevista, diga "uso práticas do Scrum" e explique a diferença.

## Pratique

Scrum ou Kanban?

1. Uma loja quer um site novo e pode opinar a cada duas semanas.
2. O suporte da escola recebe pedidos de conserto o dia inteiro.
3. Você estuda sozinho para uma prova.

> [!success]- Resposta
> 1. **Scrum:** há uma meta por ciclo e alguém para avaliar.
> 2. **Kanban:** o trabalho chega sem parar. O quadro mostra a fila, e o limite evita dez consertos pela metade.
> 3. **Kanban com meta por semana:** não há equipe, mas a meta ajuda a manter o foco.

- [ ] Montar um quadro com **A fazer**, **Em andamento (2)** e **Pronto** para o seu projeto atual.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **o Scrum só compensa quando há uma meta por ciclo e alguém para avaliar o resultado.**

- ⬆️ **De onde vem:** [[Análise Arquitetura e Engenharia|Engenharia de software]], a área que cuida de como o software é construído, inclusive do método de trabalho
- ⬅️ **Parecido:** [[Spec Driven Development]], que também divide o trabalho em tarefas pequenas, cada uma com critério de pronto
- ⬇️ **Leva a:** [[projetos/agentes/index|Agentes de IA que uso]], em que sou o Product Owner e aprovo cada entrega

## Referências

- [Guia do Scrum](https://scrumguides.org/scrum-guide.html), de Ken Schwaber e Jeff Sutherland, versão de novembro de 2020. Há [tradução para o português do Brasil](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-PortugueseBR-3.0.pdf).
- [The Kanban Guide](https://kanbanguides.org/english/), versão de maio de 2025, em inglês.
- O exemplo do mini-banco é inventado.
