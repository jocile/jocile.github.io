---
title: "🔎 Exemplo: agente revisor de projetos"
date: 2026-12-23
draft: false
description: "Como um agente de IA testa projetos antigos do GitHub, escreve o README e indica o que mostrar, corrigir ou arquivar."
tags:
  - servicos
  - inteligencia-artificial/agentes
---

> [!abstract] Resumo
> Este agente testa os meus projetos antigos do GitHub e diz o que cada um ainda vale. Eu decido o que mostrar, corrigir ou arquivar.

Eu tinha dezenas de repositórios, vários sem explicação e alguns que nem executavam. O projeto bom ficava escondido no meio dos exercícios.

## O que ele encontrou num projeto

O [sistema-bancario](https://github.com/jocile/sistema-bancario) é um exercício em Python que ficou parado no meu GitHub. O agente executou cada versão e encontrou:

| O que ele viu | O que foi feito |
| --- | --- |
| O README era só o enunciado do desafio | README novo: o que é, como executar e exercícios |
| Duas das quatro versões paravam com erro | Causa encontrada, correção testada numa cópia |
| Havia mais duas cópias do mesmo exercício | Comparação e indicação de qual guardar |
| Bom para aula, fraco como portfólio | Destino indicado: usar em aula, e não na vitrine |

A última linha é a mais importante: **o relatório diz também o que eu não gostaria de ouvir**.

## Como funciona

Cada projeto recebe três notas de 0 a 5, com o motivo de cada uma: **ensino**, **clientes** e **vagas**. O diagrama mostra o caminho:

```mermaid
flowchart LR
    accTitle: Etapas da revisão de um projeto
    accDescr: O projeto é copiado, executado e avaliado. O relatório sugere um destino, a pessoa decide, e as mudanças aprovadas chegam como pull request.
    A["Cópia<br>do projeto"] --> B["Execução<br>e testes"]
    B --> C["Notas e<br>destino sugerido"]
    C --> D{"Eu<br>decido"}
    D -->|melhorar| E["Pull request<br>para revisar"]
    D -->|arquivar| F["Repositório<br>arquivado"]
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class C,D destaque
```

> [!warning] O que o agente não faz
> - **Não mexe no código sem aprovação.** Toda mudança chega como *pull request*.
> - **Não apaga nada.** Exclusão é sempre feita por uma pessoa.
> - **Não inventa experiência.** Exercício de curso é apresentado como exercício de curso.
> - **Não garante vaga nem cliente.** Um portfólio claro ajuda, mas não substitui estudo e prática.

## Quer um agente parecido?

O mesmo modelo serve para quem procura vaga em tecnologia, para professores com anos de exercícios e para equipes com repositórios que ninguém mais conhece. Mudam os **critérios das notas** e os destinos possíveis.

Veja como funciona em [[agentes-de-ia-sob-medida|Criação de agentes de IA sob medida]] ou escreva para **[contato@jocile.com](mailto:contato@jocile.com)**.
