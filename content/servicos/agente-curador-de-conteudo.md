---
title: "🗂️ Exemplo: agente curador de conteúdo"
date: 2026-12-23
draft: false
description: "Como um agente de IA revisa e organiza as notas antigas do jocile.com em lotes pequenos, com aprovação humana antes de publicar."
tags:
  - servicos
  - inteligencia-artificial/agentes
---

> [!abstract] Resumo
> Este agente revisa e organiza as notas antigas do jocile.com em lotes pequenos. Ele prepara, eu aprovo e só então o texto é publicado.

Anos de aulas em versões antigas, páginas repetidas, links quebrados. Revisar tudo de uma vez assusta, e por isso sempre ficava para depois.

## O que mudou

O agente cuida da fila, e o meu trabalho passou a ser decidir:

| Antes | Com o agente |
| --- | --- |
| Textos espalhados em três lugares | Uma fila única, com a situação de cada texto |
| Revisar quando sobra tempo | Até quatro textos por dia, já preparados |
| Cópias do mesmo assunto | O agente procura duplicatas antes de criar algo novo |
| Cada texto com um estilo | Um **guia de estilo** escrito, que o agente segue |
| Erros descobertos pelo leitor | Comandos e códigos conferidos antes de publicar |

## Como funciona

O diagrama mostra o ciclo de um lote, da fila à publicação:

```mermaid
flowchart LR
    accTitle: Ciclo de um lote de curadoria
    accDescr: O agente escolhe textos da fila, prepara rascunhos e escreve um relatório. A pessoa aprova ou descarta. O aprovado é publicado e as decisões melhoram o guia de estilo.
    A["Fila de<br>textos antigos"] --> B["Agente prepara<br>os rascunhos"]
    B --> C["Relatório<br>curto"]
    C --> D{"Eu<br>decido"}
    D -->|aprovar| E["Publicação"]
    D -->|descartar| F["Sai da fila"]
    D -.->|ensina| G["Guia<br>de estilo"]
    G -.-> B
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class C,D destaque
```

> [!warning] O que o agente não faz
> - **Não publica sozinho.** A decisão é sempre de uma pessoa.
> - **Não substitui o especialista.** Texto jurídico, médico ou técnico crítico precisa de quem entende do assunto.
> - **Não trabalha sem limite.** Se eu não consigo revisar, ele para de produzir. Rascunho acumulado também é bagunça.
> - **Pode errar.** Por isso o relatório mostra o que ele acrescentou por conta própria.

## Quer um agente parecido?

O mesmo modelo serve para apostilas de uma escola, manuais de uma empresa ou perguntas frequentes. Mudam o **guia de estilo**, a origem dos textos e quem aprova. Para poucas páginas, revisar à mão sai mais rápido.

Veja como funciona em [[agentes-de-ia-sob-medida|Criação de agentes de IA sob medida]] ou escreva para **[contato@jocile.com](mailto:contato@jocile.com)**.
