---
title: "👨‍💻 Exemplo: agente desenvolvedor"
date: 2026-12-23
draft: false
description: "Como um agente de IA programa o app de uma confeitaria a partir de regras escritas, com testes automatizados e aprovação humana."
tags:
  - servicos
  - inteligencia-artificial/agentes
---

> [!abstract] Resumo
> Este agente programa o app de uma confeitaria a partir de **regras escritas**. Cada tarefa tem testes, e nada entra no projeto sem a minha aprovação.

Pedir código a uma IA é fácil. Difícil é saber, três meses depois, por que ele foi feito assim, se ainda funciona e quem aprovou.

## O caminho de uma regra

O [[apps-sob-medida|app da confeitaria]] é desenvolvido assim. Uma regra do negócio percorre este caminho:

| Etapa | Exemplo |
| --- | --- |
| **Regra escrita** | "Só a dona registra encomenda abaixo do prazo mínimo" |
| **Tarefa pequena** | Um item da lista, com número, tamanho e dependências |
| **Teste primeiro** | O teste é escrito e falha, porque a regra ainda não existe |
| **Código** | O agente escreve o necessário para o teste passar |
| **Revisão** | A mudança chega como *pull request*, e uma pessoa aprova |

Se alguém perguntar por que a tela bloqueia a funcionária, a resposta está escrita, numerada e testada.

## Como funciona

O método se chama **[[Spec Driven Development]]**: a especificação vem antes do código. Para organizar o tempo, sigo um **Scrum enxuto**, em que eu defino o que importa e os agentes executam:

```mermaid
flowchart LR
    accTitle: Ciclo de uma tarefa com agente
    accDescr: A pessoa define a meta e aprova o plano. O agente escreve o teste e o código e abre um pull request. A pessoa revisa e aprova ou devolve com ajustes.
    A["Eu defino<br>a meta"] --> B["Plano<br>do dia"]
    B --> C["Agente: teste<br>e código"]
    C --> D["Pull request"]
    D --> E{"Eu<br>reviso"}
    E -->|aprovar| F["Entra<br>no projeto"]
    E -->|ajustar| C
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class A,E destaque
```

> [!warning] Limites e contrapontos
> - **O agente não decide pelo negócio.** Se a regra não está escrita, ele pergunta.
> - **A revisão continua humana, e leva tempo.** O agente produz mais rápido do que uma pessoa consegue conferir, por isso limitamos as tarefas abertas.
> - **Escrever regras custa no começo.** Para um protótipo que será descartado, o método é exagero.
> - **Não substitui quem programa.** Alguém da equipe precisa entender o código que aprova.

## Quer um agente parecido?

O mesmo modelo serve para equipes pequenas que já usam IA para programar e sentem falta de um método. Mudam as **especificações**, os testes e quem revisa.

Veja como funciona em [[agentes-de-ia-sob-medida|Criação de agentes de IA sob medida]] ou escreva para **[contato@jocile.com](mailto:contato@jocile.com)**.
