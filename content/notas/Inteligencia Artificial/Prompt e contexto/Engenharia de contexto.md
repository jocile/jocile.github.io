---
title: Engenharia de contexto
aliases:
  - notas/inteligencia-artificial/engenharia-de-contexto
date: 2026-08-09
updated: 2026-12-30
description: "O que é engenharia de contexto, por que mais informação pode piorar a resposta e quatro estratégias para escolher o que a IA recebe."
tags:
  - Inteligencia-artificial/Skill
  - inteligencia-artificial/engenharia-de-contexto
Parent: "[[engenharia de prompt]]"
Friend: "[[Spec Driven Development]]"
Challenger: "[[Harness]]"
Child: "[[Agno]]"
---

> [!abstract] Resumo
> **Engenharia de contexto** é escolher o que o modelo de IA recebe a cada chamada: nem de menos, nem de mais. Esta nota explica o conceito; a prática está nas notas indicadas em cada parte.

## A mesma pergunta, três contextos

Uma cliente escreve à confeitaria: "Dá para entregar no sábado?". O modelo é o mesmo; muda só o que ele recebe:

| O modelo recebe | O que tende a acontecer |
| --- | --- |
| Só a pergunta | inventa uma resposta genérica |
| A pergunta e **tudo** o que a loja tem: um ano de conversas, catálogo e planilhas | demora, custa mais e pode usar o pedido errado |
| A pergunta, o pedido **dela**, a agenda de sábado e a regra de entrega | responde com base no que importa |

## O que é contexto

> [!info] Definição
> **Contexto** é tudo o que o modelo lê antes de responder. O espaço disponível se chama **janela de contexto** e é medido em tokens.

O modelo não guarda nada entre uma chamada e outra. O que não está no contexto, para ele, não existe.

| Parte do contexto | Exemplo | Veja na prática |
| --- | --- | --- |
| **Instruções** | papel, tom e limites | [[Rules]] |
| **Pergunta** | o pedido de agora | [[engenharia de prompt\|Engenharia de prompt]] |
| **Histórico e memória** | a conversa e os fatos da pessoa | [[Agno]] |
| **Documentos** | trechos do manual | [[RAG - Retrieval Augmented Generation\|RAG]] |
| **Ferramentas** | funções disponíveis e seus resultados | [[Langchain\|LangChain]] |

A **engenharia de prompt** cuida de escrever bem o pedido. A engenharia de contexto cuida do conjunto, e refaz a escolha **a cada chamada**.

## Por que não mandar tudo?

Quanto mais tokens no contexto, mais difícil fica para o modelo achar a informação certa. Esse efeito se chama **context rot**, a degradação do contexto. Ele é gradual e varia de um modelo para outro, mas janela maior não elimina o problema.

Por isso a meta é **o menor conjunto de informações que resolve a tarefa**. Menor não quer dizer curto: faltar uma regra importante também estraga a resposta.

## Quatro estratégias

```mermaid
flowchart TD
    accTitle: Quatro estratégias de engenharia de contexto
    accDescr: Guardar fora, selecionar, resumir e isolar são quatro formas de controlar o que entra na janela de contexto.
    G["💾 Guardar fora<br>anotar para depois"] --> C
    S["🔎 Selecionar<br>trazer só o que importa"] --> C
    R["✂️ Resumir<br>encurtar o que já passou"] --> C
    I["🧩 Isolar<br>separar por agente"] --> C
    C["📋 Janela de contexto"]
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class C destaque
```

| Estratégia | Use quando | Exemplo prático |
| --- | --- | --- |
| **Guardar fora** | a informação serve para outra hora | [[Agno]]: memória da cliente em um banco |
| **Selecionar** | há muito material e pouco interessa | [[RAG - Retrieval Augmented Generation\|RAG]] busca trechos; [[Skills]] carregam só quando a tarefa pede |
| **Resumir** | a conversa ou a pesquisa ficou longa | [[Spec Driven Development\|SDD]]: a pesquisa vira um plano, e o código começa em uma janela limpa |
| **Isolar** | uma parte exige muita leitura | [[Nota, skill ou agente]]: o subagente lê muito e devolve só o resumo; [[Agno#Um agente ou um time?\|Agente ou time?]] mostra o custo em tokens |

Quem executa essas estratégias é o programa em volta do modelo. O [[Harness]] mostra essa montagem em poucas linhas de Python.

> [!warning] Cada estratégia tem um risco
> - **Guardar** um fato errado repete o erro em toda conversa.
> - **Selecionar** o trecho errado gera uma resposta errada e confiante.
> - **Resumir** demais apaga um detalhe que faria falta depois.
> - **Isolar** faz um agente decidir sem saber o que o outro decidiu.

> [!example]- No assistente de código
> Em ferramentas como Claude Code, Cursor e [[Antigravity ide|Antigravity]], o contexto do projeto mora em arquivos:
>
> | Recurso | Quando entra no contexto |
> | --- | --- |
> | [[Rules]], como `CLAUDE.md` e `GEMINI.md` | sempre |
> | [[Skills]] | quando a tarefa combina com a descrição |
> | [[Workflows]] | quando você chama, em geral com `/` |
> | [[Product Requirement Document\|PRD]] e outros documentos | quando você ou o agente os abre |
>
> Regra que só vale para um tipo de tarefa ocupa espaço o tempo todo. Transforme-a em skill.

## Pratique

Escolha uma pergunta que você faz com frequência a uma IA:

- [ ] Liste o que ela **precisa** saber para responder bem
- [ ] Faça a pergunta sem contexto e depois só com essa lista
- [ ] Retire um item por vez: qual deles não fez falta?

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **dê ao modelo o mínimo que a tarefa exige, não tudo o que você tem.**

- ⬆️ **De onde vem:** [[engenharia de prompt|Engenharia de prompt]], que cuida do pedido; aqui a escolha se estende a tudo o que vai com ele
- ⬅️ **Parecido:** [[Spec Driven Development]], que divide o trabalho em fases para cada uma começar com pouco contexto
- ➡️ **Contesta:** [[Harness]], porque o contexto certo não basta: faltam limites, testes e controle do que o agente executa
- ⬇️ **Leva a:** [[Agno]], onde cada parte do contexto vira um parâmetro em Python

> [!note]- Referências
> - [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), da Anthropic: definição, *context rot* e o menor conjunto de informações
> - [Context Engineering for Agents](https://www.langchain.com/blog/context-engineering-for-agents), do LangChain: as quatro estratégias (*write, select, compress, isolate*)
> - [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents), da Cognition: o risco de isolar agentes que tomam decisões
> - [Antigravity: o jeito certo de construir com IA](https://www.youtube.com/watch?v=VUVy4NKV_WE), em vídeo: regras, workflows e skills
