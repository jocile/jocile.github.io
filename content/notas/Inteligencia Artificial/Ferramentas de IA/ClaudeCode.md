---
title: Claude Code
description: "Como uso o Claude Code para programar e cuidar deste site: primeiros passos, recursos principais e cuidados."
tags:
  - Inteligencia-artificial/Ferramentas
---

> [!abstract] O agente que programa comigo
> O Claude Code, da Anthropic, lê os arquivos de um projeto, escreve código e roda comandos, sempre dentro do que autorizo.

## Comece por aqui

1. Instale pelo PowerShell:

   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```

2. Na pasta do projeto, abra o Claude:

   ```powershell
   cd meu-projeto
   claude
   ```

3. Peça algo que só lê arquivos:

   ```text
   Explique este projeto para um aluno iniciante.
   ```

> [!warning] Precisa de conta paga
> O plano gratuito não inclui o Claude Code. Sem assinatura, dá para testar com [[Guia Claude Code com Ollama|modelos locais]].

## Como eu uso

A regra vem antes do código, como no [[Spec Driven Development]], e nada entra sem o meu sim.

```mermaid
flowchart LR
    accTitle: Como trabalho com o Claude Code
    accDescr: Escrevo a regra, o Claude escreve o teste e o código, e os testes rodam. Se falham, ele corrige. Se passam, eu decido se a mudança entra no projeto ou se a regra precisa mudar.
    R["Escrevo<br>a regra"] --> C["Claude escreve<br>teste e código"]
    C --> T{"Testes<br>passam?"}
    T -->|Não| C
    T -->|Sim| A{"Eu<br>aprovo?"}
    A -->|Não| R
    A -->|Sim| P["Entra no<br>projeto"]
```

| Onde | O que ele faz | O que fica comigo |
| --- | --- | --- |
| [[App para confeitaria]] | Escreve código e testes | As regras do negócio |
| Este site | Revisa notas e ajusta o visual | O que vai ao ar |
| [[projetos/index\|Meus projetos]] | Procura falhas | Aceitar ou recusar |

## Quatro recursos

| Recurso | Para que serve | Exemplo |
| --- | --- | --- |
| Regras | CLAUDE.md, lido no início da conversa | [Regras deste site](https://github.com/jocile/jocile.github.io/blob/v5/CLAUDE.md) |
| [[Skills\|Skill]] | Passo a passo de uma tarefa | [Diagramas Mermaid](https://github.com/jocile/jocile.github.io/blob/v5/.claude/skills/mermaid-quartz/SKILL.md) |
| Sub-agente | Especialista com conversa própria | [[agente-curador-de-conteudo\|Jerônimo]] |
| [[Model Context Protocol\|MCP]] | Ligação com outros programas | Notion, Figma, Google Drive |

> [!example]- Criar o CLAUDE.md
> Digite `/init`. O Claude lê o projeto e escreve a primeira versão. Depois, acrescente uma regra a cada erro que não quiser ver de novo:
>
> ```markdown
> - Responda em português do Brasil.
> - Rode os testes antes de dizer que terminou.
> - Nunca publique sem o meu sim.
> ```

> [!example]- Criar uma skill
> Salve o arquivo em um destes lugares:
>
> - `.claude/skills/<nome>/SKILL.md`, para valer só no projeto
> - `~/.claude/skills/<nome>/SKILL.md`, para valer em todos os seus projetos
>
> ```markdown
> ---
> name: criar-dashboard
> description: Cria dashboards claros e responsivos. Use ao criar ou revisar telas com gráficos e indicadores.
> ---
>
> 1. Leia o design system do projeto antes de começar.
> 2. Faça primeiro o layout do celular.
> 3. Destaque no máximo três indicadores.
> 4. Explique as decisões de design.
> ```
>
> O Claude usa a `description` para decidir quando chamar a skill. Você também pode chamá-la com `/criar-dashboard`, e `/skills` mostra todas.

> [!example]- Criar um sub-agente
> Salve como `.claude/agents/revisor.md`:
>
> ```markdown
> ---
> name: revisor
> description: Revisa o código e aponta falhas. Use depois de cada mudança.
> tools: Read, Glob, Grep
> ---
>
> Procure erros, testes que faltam e nomes confusos.
> Entregue uma lista, do mais grave ao mais leve.
> ```
>
> Só com essas três ferramentas, ele lê o projeto, mas não altera nada.
>
> Vários sub-agentes podem trabalhar ao mesmo tempo:
>
> ```text
> Suba três sub-agentes em paralelo. Cada um cria uma versão diferente
> do dashboard com os dados da pasta @vendas. Depois, compare as três.
> ```

> [!example]- Conectar um MCP
> Este exemplo liga o Claude Code ao Notion. Rode no terminal:
>
> ```powershell
> claude mcp add --transport http notion https://mcp.notion.com/mcp
> claude mcp list
> ```
>
> Se aparecer `Needs authentication`, abra o Claude Code, digite `/mcp` e faça o login. Depois, basta pedir:
>
> ```text
> Resuma os dados da pasta @vendas e crie uma página no Notion com o resultado.
> ```

> [!info]- Comandos úteis
> | Comando | Para que serve |
> | --- | --- |
> | `/plan` | Ver o plano antes de ele mudar qualquer arquivo |
> | `Shift+Tab` | Trocar o modo de permissão |
> | `@arquivo` | Apontar um arquivo ou uma pasta |
> | `/model` | Trocar o modelo |
> | `/context` | Ver o que ocupa a memória da conversa |
> | `/compact` | Resumir a conversa para liberar espaço |
> | `/clear` | Começar uma conversa nova |
> | `/tasks` | Ver os sub-agentes em execução |
> | `/permissions` | Escolher o que ele pode fazer sem perguntar |

> [!bug]- Quando algo não funciona
> - **A skill não é usada:** confira se ela aparece em `/skills` e deixe a `description` mais clara.
> - **O MCP não conecta:** veja a situação com `claude mcp list` e refaça o login em `/mcp`.
> - **As respostas pioraram numa conversa longa:** use `/compact` ou comece outra com `/clear`.

## Cuidados

- **Confira tudo:** ele erra com a mesma segurança com que acerta.
- **Proteja os dados:** nada de senhas nem dados de clientes.
- **Peça o plano** antes de mudanças grandes.

> [!note]- Para aprender mais
> - [Claude Code 101](https://academy.claude.com/courses/claude-code-101), curso gratuito da Anthropic
> - [Documentação oficial](https://code.claude.com/docs/pt/overview)
> - Vídeo: [Claude Code MasterClass - Do ZERO ao EXPERT em 30 minutos](https://www.youtube.com/watch?v=CDrPw6vvxwc), da Asimov Academy
> - Vídeo: [O Guia Completo do Claude em 2026](https://www.youtube.com/watch?v=R8zzSZTXzb4), da Hashtag, com [[O Guia Completo do Claude em 2026|resumo em nota]]
> - Notas ligadas: [[agentes de ia|agentes de IA]] e [[Harness]]
