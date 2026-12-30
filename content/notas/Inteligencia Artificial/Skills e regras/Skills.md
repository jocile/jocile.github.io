---
title: Skills
date: 2026-08-09
updated: 2026-12-30
aliases:
  - Skill
  - notas/inteligencia-artificial/skills
description: "O que é uma skill, como ela economiza contexto, como criar a primeira e por que ela completa o agente em vez de substituí-lo."
tags:
  - Inteligencia-artificial/Skill
Parent: "[[Engenharia de contexto]]"
Friend: "[[Workflows]]"
Challenger: "[[Rules]]"
Child: "[[Repositorios de Skills]]"
---

> [!abstract] Resumo
> Uma **skill** é uma pasta com instruções que o agente de IA lê quando a tarefa pede. Escrevemos o procedimento uma vez, e ele passa a trabalhar do nosso jeito sempre que precisar.

## Uma skill funcionando

Um professor corrige projetos em Python e repete as mesmas orientações a cada conversa. No Claude Code, ele cria o arquivo `.claude/skills/corrigir-projeto/SKILL.md`:

```markdown
---
name: corrigir-projeto
description: Corrige projetos de alunos em Python. Use quando o professor pedir para corrigir, avaliar ou dar retorno sobre um projeto.
---

1. Leia os critérios em `criterios.md`, nesta pasta.
2. Rode o programa e anote os erros.
3. Escreva dois pontos fortes e até três melhorias, com o trecho do código.
4. Não dê a nota. Pergunte ao professor.
```

**Preveja antes de testar:** o professor escreve "avalie este projeto", sem citar a skill. Ela entra em ação?

> [!success]- Resposta
> Deve entrar, porque o pedido combina com a **description**. É por ela que o agente decide. Também dá para chamar direto, com `/corrigir-projeto`.

## Por que ela economiza contexto

A skill entra na conversa por partes, e só o necessário ocupa espaço. Isso se chama **progressive disclosure**, ou revelação progressiva:

```mermaid
timeline TD
    title Como uma skill entra no contexto
    Ao abrir a conversa : O agente vê só o nome e a descrição
    Quando a tarefa combina : Ele lê o SKILL.md inteiro
    Se precisar de mais : Abre os outros arquivos ou roda um script
```

É a estratégia de **selecionar**, explicada em [[Engenharia de contexto]].

## Skill ou agente?

Os dois não competem. O **agente** é quem trabalha: um modelo com ferramentas. A **skill** é o manual que ele consulta.

| | Skill | Agente |
| --- | --- | --- |
| **O que é** | instruções em arquivos | um modelo que usa ferramentas |
| **Trabalha sozinha?** | não, precisa de um agente que a leia | sim |
| **Ferramentas** | pode trazer scripts, que o agente executa | decide quais usar e quando |
| **Memória** | não guarda a conversa | depende de como foi montado |
| **Para mudar** | edite o arquivo | edite a configuração ou o código |

Para decidir o que criar em cada caso, veja [[Nota, skill ou agente]].

> [!warning] Cuidados
> - **Ela não aprende sozinha.** Só melhora quando alguém, ou o próprio agente a seu pedido, edita o arquivo.
> - **Descrição vaga não funciona.** Escreva nela os pedidos que você faz de verdade.
> - **Skill de terceiros pode trazer scripts.** Leia tudo antes de instalar.

> [!quote]- "Agora eu só uso skills": o que essa ideia acerta
> Um [vídeo](https://www.youtube.com/watch?v=h_l8wCr7M2Q) popular defende trocar os agentes por skills. A crítica vale para quem cria um agente só para **guardar instruções**: nesse caso, uma skill é mais simples de manter. Mas alguém ainda precisa executar a tarefa, e esse alguém é um agente. Um agente separado continua útil quando há muita leitura ou quando ele precisa de limites próprios.

> [!example]- O que mais dá para fazer com skills
> | Uso | Exemplo |
> | --- | --- |
> | Desenvolvimento | mensagem de commit no padrão da equipe |
> | Documentos | proposta comercial com roteiro de perguntas e modelo |
> | Revisão | conferir SEO, desempenho ou regras do banco de dados |
> | Interface | gerar componentes a partir do Google Stitch, ligado por [[Model Context Protocol\|MCP]] |
>
> Coleções prontas: [[Repositorios de Skills|Repositórios de skills]], [[Antigravity Awesome Skills]] e [[Antigravity Kit]].

## Pratique

- [ ] Ache uma orientação que você já repetiu três vezes a uma IA
- [ ] Escreva um `SKILL.md` com a descrição e até cinco passos
- [ ] Peça a tarefa **sem** citar a skill e veja se ela entra em ação

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **escreva o procedimento uma vez e carregue-o só quando a tarefa pedir.**

- ⬆️ **De onde vem:** [[Engenharia de contexto]], que explica por que não deixar tudo carregado o tempo todo
- ⬅️ **Parecido:** [[Workflows]], que também guardam um passo a passo, mas esperam você chamar
- ➡️ **Contesta:** [[Rules|Regras]], porque o que nunca pode falhar não deve depender de o agente decidir carregar
- ⬇️ **Leva a:** [[Repositorios de Skills|Repositórios de skills]], com exemplos prontos para estudar

> [!note]- Referências
> - [Skills no Claude Code](https://code.claude.com/docs/pt/skills), na documentação oficial
> - [Agent Skills](https://agentskills.io/home), o padrão aberto seguido por várias ferramentas
> - [Agent Skills no VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-skills)
> - Vídeos: [Antigravity Skills](https://www.youtube.com/watch?v=xhlSi0Sc6dc) e [Agora a Anthropic revolucionou tudo de novo](https://www.youtube.com/watch?v=yPoSJbLxbS8)
