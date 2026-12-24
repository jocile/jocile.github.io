---
title: "Cursos de Inteligência Artificial"
aliases:
  - notas/inteligencia-artificial/cursos-de-inteligência-artificial
date: 2026-02-14
draft: false
tags:
  - inteligencia-artificial/cursos
  - formacao
description: "Cursos para começar em Inteligência Artificial, agentes com CrewAI e automação com n8n, na ordem em que vale a pena estudar."
migrado_de: 23-Inteligencia-Artificial/Cursos de Inteligência Artificial.md
---

> [!abstract] Resumo
> Aqui você encontra por onde começar em **Inteligência Artificial**, conforme o seu objetivo, e a ordem certa das trilhas de **CrewAI** e **n8n**. Os links foram conferidos em 23/12/2026.

## Qual é o seu primeiro curso?

Ache a linha que parece com você e comece só por ela:

| Eu quero... | Comece por | Idioma |
| --- | --- | --- |
| entender o que é IA, sem programar | [Aplicações Práticas da Inteligência Artificial](https://github.com/digitalinnovationone/aplicacoes-praticas-ia) (material do curso) | português |
| ver agentes de IA em ação | [Criando Aplicações de IA com Agentes Autônomos](https://www.youtube.com/watch?v=oU98LPJzGCQ) (vídeo) | português |
| criar uma equipe de agentes com Python | [[#CrewAI cinco cursos em ordem\|trilha de CrewAI]] | português |
| automatizar tarefas quase sem código | [[#n8n três cursos em ordem\|trilha de n8n]] | português |
| entender como os modelos de linguagem funcionam | [LLM Course, da Hugging Face](https://huggingface.co/learn/llm-course/pt/chapter1/1) | português, em parte |

> [!todo] Antes de se inscrever
> Escreva em uma frase o que você quer **construir** com o curso. Exemplo: "um agente que resume as dúvidas dos clientes do mini-banco". Se a frase não sair, comece pela primeira linha da tabela.

## CrewAI: cinco cursos em ordem

O [[Crewia|CrewAI]] é um framework em Python para montar equipes de agentes. A DIO dividiu o assunto em cinco cursos curtos, e cada um pede o anterior como pré-requisito:

```mermaid
flowchart TD
    A["1. Fundamentos"] --> B["2. Instalação"]
    B --> C["3. Estrutura de projetos"]
    C --> D["4. Primeiro agente"]
    D --> E["5. Tarefas e papéis"]
```

| Ordem | Curso | Material no GitHub | Ao final você consegue |
| --- | --- | --- | --- |
| 1 | [Fundamentos do CrewAI](https://www.dio.me/courses/fundamentos-do-crewai-conceitos-e-ecossistema) | [repositório](https://github.com/digitalinnovationone/fundamentos-crewai-conceitos-ecossistema) | explicar agente, tarefa e papel |
| 2 | [Instalação e Configuração](https://www.dio.me/courses/instalacao-e-configuracao-do-crewai) | [repositório](https://github.com/digitalinnovationone/instalacao-configuracao-crewai) | preparar o ambiente e as variáveis |
| 3 | [Estrutura de Projetos](https://www.dio.me/courses/estrutura-de-projetos-com-crewai) | [repositório](https://github.com/digitalinnovationone/estrutura-projetos-crewai) | organizar pastas e módulos |
| 4 | [Primeiros Passos: seu primeiro agente](https://www.dio.me/courses/primeiros-passos-criando-seu-primeiro-agente-com-crewai) | [repositório](https://github.com/digitalinnovationone/primeiros-passos-criando-seu-primeiro-agente-com-crewai) | criar e executar um agente |
| 5 | [Tarefas e Papéis](https://www.dio.me/courses/configuracao-de-tarefas-e-papeis-em-crewai) | [repositório](https://github.com/digitalinnovationone/configuracao-tarefas-papeis-crewai) | fazer vários agentes colaborarem |

Para ouvir quem criou a ferramenta, o brasileiro João Moura dá o curso [Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/courses/multi-ai-agent-systems-with-crewai), em inglês, com cerca de 3 horas.

## n8n: três cursos em ordem

O [[n8n]] automatiza tarefas ligando blocos na tela.

1. [Conceitos e Instalação](https://www.dio.me/courses/primeiros-passos-com-n8n-conceitos-e-instalacao)
2. [Navegação e Interface](https://www.dio.me/courses/navegacao-e-interface-do-n8n)
3. [Criação de Workflows Simples](https://www.dio.me/courses/criacao-de-workflows-simples-no-n8n)

Depois deles, a [n8n Academy](https://learn.n8n.io/), da própria empresa, aprofunda em integrações e agentes, em inglês.

## Formações mais longas

- [[Machine Learning Especialist]]: a formação em Machine Learning.
- [[Excel com Inteligencia Artificial|Excel com Inteligência Artificial]]: IA para quem trabalha com planilhas.

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Certificado não é portfólio.** Um projeto pequeno publicado no GitHub mostra mais do que cinco certificados sem projeto.
> - **Curso de ferramenta envelhece rápido.** Se um comando da aula falhar, confira a [documentação do CrewAI](https://docs.crewai.com/pt-BR) antes de achar que o erro é seu.
> - **Agente pode custar dinheiro.** Cada passo chama um modelo, e muitos modelos cobram por uso. Para treinar sem gastar, use um modelo local com o [[Ollama local|Ollama]].
> - **Inscrição e preço mudam.** Bootcamps abrem e fecham turmas; confira na página antes de se planejar.

## Pratique

- [ ] Escolha **um** curso da primeira tabela e marque na agenda o horário da primeira aula.
- [ ] Ao terminar, publique no GitHub um projeto que resolva a frase que você escreveu no começo.
- [ ] Anote o que aprendeu com o [[Método Cornell]].

## Conexões

- **Antes dos cursos:** [[Inteligência Artificial]] e [[engenharia de prompt|Engenharia de prompt]]
- **Sobre agentes:** [[agentes de ia|Agentes de IA]]
- **Python do zero:** [[Roteiro de aprendizagem em Python]]
