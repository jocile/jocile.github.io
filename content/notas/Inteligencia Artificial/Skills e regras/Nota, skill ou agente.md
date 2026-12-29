---
title: "Nota, skill ou agente: qual criar?"
date: 2026-12-27
draft: true
tags:
  - inteligencia-artificial/skill
  - inteligencia-artificial/agentes
description: "Como decidir entre escrever uma nota, criar uma skill ou montar um agente no Claude Code, com um exemplo que passa pelos três."
Parent: "[[Engenharia de contexto]]"
Friend: "[[Rules]]"
Challenger: "[[Skills]]"
Child: "[[Repositorios de Skills]]"
---

> [!abstract] Resumo
> A **nota** guarda o que sabemos, a **skill** guarda como fazemos e o **agente** faz um trabalho à parte e devolve o resultado. Aqui aprendemos a escolher, começando sempre pelo mais simples.

## Um exemplo que passa pelos três

Um professor corrige projetos em Python e quer a ajuda da IA. Veja como a mesma tarefa pede coisas diferentes:

| O que ele precisa | O que criar | Por quê |
| --- | --- | --- |
| Lembrar os critérios de correção | **Nota** | é conteúdo, para ler e atualizar |
| Corrigir sempre do mesmo jeito | **Skill** | é um procedimento que se repete |
| Conferir 30 repositórios de uma vez | **Agente** | é muita leitura, e só o resumo interessa |

Os três se combinam: o agente segue a skill, e a skill manda ler a nota.

## Como decidir

```mermaid
flowchart TD
    A[O que eu quero guardar?] --> B{É um procedimento?}
    B -- Não, é conhecimento --> N[Nota]
    B -- Sim --> C{Já repeti e o formato parou de mudar?}
    C -- Ainda não --> D[Faça na conversa e anote]
    C -- Sim --> S[Skill]
    S --> E{Lê muita coisa ou precisa de limites próprios?}
    E -- Não --> F[A skill basta]
    E -- Sim --> G[Agente que usa a skill]
```

## As diferenças

| | Nota | Skill | Agente |
| --- | --- | --- | --- |
| **Guarda** | conteúdo | procedimento | papel, ferramentas e limites |
| **Quem usa** | pessoas e a IA | a IA, durante a conversa | a IA, em uma conversa separada |
| **Quando entra** | quando alguém abre | quando a tarefa combina com a descrição | quando a conversa principal delega |
| **O que volta** | nada, é leitura | o trabalho acontece na sua frente | só o resultado |
| **Conversa com você** | não | sim, a cada passo | pouco, enquanto trabalha |

> [!info] Por que o agente trabalha separado?
> Cada subagente tem a **própria janela de contexto**. Ele pode ler cem arquivos sem encher a conversa principal. Em troca, começa sem saber o que vocês conversaram.

E as [[Rules|regras]], como o arquivo `CLAUDE.md`? Elas valem o tempo todo. Quando um trecho das regras vira um passo a passo, é hora de criar uma skill.

## Global ou do projeto?

| Onde fica | Vale para | Use quando |
| --- | --- | --- |
| `~/.claude/skills/` | todos os seus projetos | a skill é pessoal |
| `.claude/skills/` | aquele projeto | a equipe precisa dela, ou ela depende do código dali |

Para agentes, a lógica é a mesma, nas pastas `agents/`. Se duas skills tiverem o mesmo nome, a pessoal vence a do projeto.

> [!warning] Repositório público
> Skill de projeto vai junto com o código. Não escreva nela nome de usuário, senha ou caminho de pasta privada.

## Erros comuns

- **Criar um agente para tudo.** Se você precisa responder perguntas no meio do trabalho, a skill funciona melhor.
- **Criar a skill cedo demais.** Antes da segunda ou terceira repetição, ainda não sabemos qual é o padrão.
- **Descrição vaga.** É pela descrição que a IA decide usar a skill. Escreva os pedidos reais: "corrigir projeto", "avaliar atividade".
- **Pedir julgamento a um script, ou conta à IA.** O que tem resposta certa vai em script; o que pede escolha fica na instrução.

## Pratique

Decida o que criar em cada caso:

- [ ] Os comandos do Git que você sempre esquece
- [ ] O roteiro para publicar uma aula, com seis passos fixos
- [ ] Procurar links quebrados em 400 páginas e receber uma lista

> [!success]- Resposta
> 1. **Nota:** é consulta.
> 2. **Skill:** é procedimento que se repete.
> 3. **Agente**, ou até um script: é muita leitura, e só a lista interessa.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **escolha pelo problema, não pela ferramenta mais poderosa.**

- ⬆️ **De onde vem:** [[Engenharia de contexto]], que separa o que a IA sabe sempre do que ela carrega só na hora
- ⬅️ **Apoia:** [[Rules|Regras]], que completam o trio com o que vale o tempo todo
- ➡️ **Contesta:** [[Skills]], que defende trocar os agentes por skills em vez de combinar os dois
- ⬇️ **Leva a:** [[Repositorios de Skills|Repositórios de skills]], com exemplos prontos para estudar

## Referências

- [Skills no Claude Code](https://code.claude.com/docs/pt/skills)
- [Subagentes no Claude Code](https://code.claude.com/docs/pt/sub-agents)
