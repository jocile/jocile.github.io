---
title: ℹ️ Sobre este site
description: "O que há no site do professor Jocilé, como se orientar por ele e como as notas são escritas, revisadas e publicadas."
---

> [!abstract] Um jardim digital
> Este é o caderno aberto do [[professor_Jocile|professor Jocilé]], com aulas, notas e projetos. Num blog, os textos saem prontos. Aqui, eu corrijo e amplio as notas com o tempo, e a data no topo mostra a última mudança.

## O que você encontra

| Parte do site | O que tem |
| --- | --- |
| [[turmas/index\|🧑‍💼 Turmas]] | Aulas de cada curso, com exercícios |
| [[notas/index\|📄 Notas]] | Programação, [[notas/Inteligencia Artificial/index\|inteligência artificial]], [[notas/Arquitetura-de-Sistemas/index\|arquitetura de sistemas]] e [[notas/Web designer/index\|web design]] |
| [[projetos/index\|💻 Projetos]] | Código em Python, Java, React, PHP e outros |
| [[servicos/index\|💼 Serviços]] | Aplicativos personalizados para pequenos negócios |
| [[Formacao/index\|🎓 Formação]] | Cursos que fiz e que faço, com o progresso |
| [[teologia/index\|📖 Teologia]] | Estudos bíblicos, como [[teologia/Escatologia/index\|Escatologia]], [[teologia/Cristologia/index\|Cristologia]] e [[teologia/Novo Testamento/index\|Novo Testamento]] |
| [[vagas/index\|📌 Vagas]] | Onde procurar trabalho em tecnologia |

A teoria fica em Notas, e as aulas apontam para ela.

## Como se orientar

- **Pesquisar** procura em todo o site.
- **Abrir mapa da nota** desenha as notas ligadas à que você está lendo.
- **[Tópicos](/tags/)** separa tudo por assunto.

## Como uma nota chega até aqui

Escrevo no [[Obsidian]]. Agentes de IA, como o [[agente-curador-de-conteudo|Jerônimo]], ajudam na revisão, e só vai ao ar o que eu aprovo.

```mermaid
flowchart LR
    accTitle: Caminho de uma nota até o site
    accDescr: Escrevo a nota no Obsidian, agentes de IA ajudam a revisar e eu decido. Se aprovo, o GitHub publica no site. Se não aprovo, a nota volta para a escrita.
    A["Escrevo no<br>Obsidian"] --> B["Agentes de IA<br>ajudam a revisar"]
    B --> C{"Eu<br>aprovo?"}
    C -->|Sim| D["O GitHub<br>publica"]
    C -->|Não| A
```

> [!info]- Ferramentas que uso
> - **Escrita:** [[markdown|Markdown]] no Obsidian, com [[Plugins do Obsidian|plugins]] como Dataview e Excalidraw
> - **IA:** [[ClaudeCode|Claude Code]], os [[projetos/agentes/index|agentes que criei]], [[Notebooklm|NotebookLM]] e [[Ollama local|Ollama]], que roda no meu computador
> - **Publicação:** [código no GitHub](https://github.com/jocile/jocile.github.io), [Quartz 5](https://quartz.jzhao.xyz/) e [GitHub Pages](https://docs.github.com/pt/pages)

> [!quote]- Arquiteto, jardineiro ou bibliotecário?
> Alguns dizem que existem três tipos de anotadores. Arquitetos gostam de planejar, jardineiros gostam de cultivar e bibliotecários gostam de colecionar. Eu gosto de um pouquinho de cada.

## Encontrou um erro?

Conte nas [discussões do GitHub](https://github.com/jocile/jocile.github.io/discussions) ou por [e-mail](mailto:contato@jocile.com). Sugestões também são bem-vindas.
