---
title: ClaudeCode
description: "agente que pode executar tarefas complexas de programação e automação de ponta a ponta"
tags: 
  - Inteligencia-artificial/Ferramentas
---
# Claude Code Guia Avançado: Dominando Agentes Multiplicadores

> [!summary] O Claude Code não é apenas mais um chatbot de perguntas e respostas, criado pela Anthropic, ele é uma aplicação que roda dentro do seu terminal, permitindo que a IA controle o seu computador, execute comandos, analise arquivos, rode testes e até tire prints da tela. É, essencialmente, um agente que pode executar tarefas complexas de programação e automação de ponta a ponta.

> [!tip] Aprenda a transformar o Claude Code de uma ferramenta útil para um **multiplicador de produtividade** usando Model Context Protocol (MCP), Skills personalizadas e Sub-agentes em paralelo.

## Visão Geral Avançada

O Claude Code vai muito além da programação tradicional. Ao combinar **MCPs** ([[Model Context Protocol|Model Context Protocol]]), **[[Skills]] customizadas** e **Sub-agentes**, você cria uma infraestrutura de [[agentes de ia]] que pode:
- Conectar-se a ferramentas externas sem limites
- Especializar-se em tarefas específicas com prompts reutilizáveis
- Executar múltiplos projetos simultaneamente em paralelo

## Antes de Começar (Pré-requisitos Avançados)

- Ter uma assinatura paga do Claude (Pro ou superior) ou uma conta no [Claude Console](https://platform.claude.com/). O plano gratuito não inclui o Claude Code
- Conhecimento intermediário do Claude Code básico
- Familiaridade com terminal e estrutura de projetos
- Acesso a ferramentas externas que deseja integrar (Google Drive, Notion, Figma, etc.)

## Parte 1: Model Context Protocol (MCP) - Expandindo o Universo da IA

### O que é MCP?

O **[[Model Context Protocol]]** permite conectar o Claude Code a qualquer ferramenta externa. Enquanto o Claude básico opera no terminal do seu computador, os MCPs expandem seus "olhos e mãos" para ferramentas nativas de outras plataformas:
- 📧 Gmail/Google Calendar
- 🎨 Figma (design)
- ✍️ Notion (documentação)
- ☁️ Google Drive/OneDrive
- 🔗 Microsoft Teams/Office 365

>[!important] Sem MCPs, o Claude Code trabalha com os seus arquivos, o terminal e a web. Com MCPs ativos, ele vira um agente autônomo capaz de acessar e modificar seus dados em plataformas externas.

### Como Configurar um MCP (Passo a Passo)

#### Passo 1: Obter o endereço do servidor MCP

Copie o endereço (URL) que a ferramenta informa na documentação dela.

**Exemplos práticos:**
- **Figma:** Conecte-se para ler/arquivar designs com prompts como *"Me mostre as capas dos projetos anteriores"*
- **Google Drive:** Acesse documentos e planilhas diretamente no código do agente
- **Notion/Bases:** Crie ou edite páginas/documents sem sair do terminal

#### Passo 2: Instalar o MCP no terminal

Este exemplo conecta o Notion:

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
claude mcp list
```

O segundo comando mostra se a conexão funcionou. Se aparecer `Needs authentication`, abra o Claude Code, digite `/mcp` e faça o login.

#### Passo 3: Usar o MCP no Projeto Real

Com o MCP conectado, basta pedir em português. Use `@` para apontar um arquivo ou uma pasta:

```text
Analise os dados da pasta @DT7 e crie uma página no Notion com o resumo das vendas.
```

**Fluxo recomendado:**
1. **Modo Planejamento:** Digitar `/plan` ou apertar `Shift+Tab`, e pedir para o Claude criar o plano + usar MCP de desenho (Sketchpad)
2. **Revisão humana:** Aprovar o design antes da implementação final
3. **Execução:** Apertar `Shift+Tab` até o modo `acceptEdits`, que aceita as edições de arquivos sem perguntar a cada uma

## Parte 2: Skills - Especialização do Agente

### O que são Skills?

**Skills** são arquivos Markdown personalizados que funcionam como "plugins" de comportamento para o Claude Code. Eles contêm prompts especializados e instruções reutilizáveis que carregam apenas quando necessário para a tarefa específica.

>[!info] **Analogia:** Pense em Skills como specializações profissionais - um médico tem skills diferentes de um advogado, assim você pode fazer seu agente se comportar como especialista front-end ou designer UI/UX.

### Estrutura de Arquivo Skill Recomendada

```markdown
---
name: frontend-design-expert
description: Cria interfaces modernas e responsivas. Use ao criar ou revisar dashboards, layouts e telas.
---

# Frontend Design Expert

## Instruções

- Priorizar designs com animações sutis e micro-interações
- Usar a paleta de cores do design system fornecido
- Criar primeiro o layout do celular (mobile-first)
- Organizar os filtros por categoria

## Regras de ouro

1. Revisar o design system antes de criar componentes
2. Priorizar acessibilidade e usabilidade sobre estética
3. Explicar as decisões de design importantes
4. Sugerir variações quando houver mais de uma boa solução
```

A `description` é o campo mais importante: é por ela que o Claude decide quando usar a skill. Para chamar a skill direto, digite `/` e o nome dela.

### Onde Salvar Skills?

Dois locais principais:
1. **`~/.claude/skills/<nome>/SKILL.md`** - Valem para todos os seus projetos
2. **`.claude/skills/<nome>/SKILL.md`** - Valem só para o projeto (recomendado para experimentação)

```bash
mkdir -p .claude/skills/frontend-design-expert
nano .claude/skills/frontend-design-expert/SKILL.md
```

Para ver as skills disponíveis, digite `/skills` no Claude Code.

## Parte 3: Sub-Agentes - Multiplicando a Produtividade

### O que são Sub-Agents?

**Sub-agentes** permitem que o Claude Code instancie múltiplas versões de si mesmo para trabalhar **em paralelo**. Em vez de uma única IA fazendo tudo sequencialmente, você pode ter 3-10 agentes trabalhando simultaneamente em diferentes tarefas relacionadas.

>[!important] O que antes levava horas (ou semanas) hoje roda em minutos com paralelismo massivo - como se contratasse um time inteiro dentro do terminal.

### Por que usar Sub-Agents?

| Cenário | Sem Sub-agentes | Com 3x Sub-agentes |
|---------|-----------------|-------------------|
| Criar dashboard | ~4 horas sequenciais | ~15 min em paralelo |
| Revisão de código complexo | Review iterativo lento | Análise simultânea por especialistas |
| Brainstorming criativo | Ideias lineares limitadas | 3+ direções exploradas ao mesmo tempo |

### Passo a Passo para Criar Sub-Agentes Paralelos

#### Passo 1: Preparar o Contexto Base Comum

Crie um arquivo de contexto compartilhado que todos os sub-agentes receberão:

```markdown
# Dashboard Design Challenge - Briefing Common

**Objetivo:** 

Criar variações inovadoras do dashboard de vendas baseado no design system fornecido.

**Requisitos obrigatórios para TODOS os agentes:**

- Respeitar estritamente o sistema de cores e tipografia definido
- Manter consistência com os dados da DT7 (pasta anexada)
- Focar em UI única, não funcional diferente dos outros

**Critérios de sucesso:**

1. Originalidade visual > familiaridade
2. Clareza hierárquica entre métricas principais/secundárias  
3. Navegação intuitiva e descoberta natural da informação
4. Design que transcende templates genéricos comuns
```

#### Passo 2: Instalar Skill de Frontend (Pré-requisito)

Salve a skill da Parte 2 em `.claude/skills/`. Os sub-agentes também podem usar as skills do projeto.

#### Passo 3: Iniciar Sub-Agents em Paralelo (Exemplo Prático)

**Prompt completo:**

```text
Use a skill frontend-design-expert e suba três sub-agentes em paralelo para criar variações do nosso dashboard. Peça que sejam bem criativos.

Briefing comum:
- Analise o design system fornecido
- Use os dados da pasta @DT7 como base
- Crie 3 identidades visuais completamente diferentes uma da outra
```

#### Passo 4: Gerenciar Sub-Agents em Tempo Real

Durante a execução, você verá múltiplos agentes trabalhando simultaneamente. Para controlar o fluxo:

**Opções de comando:**

| Comando | Quando usar |
|---------|-------------|
| `/tasks` | Ver os sub-agentes em execução e os que já terminaram |
| `/model` | Trocar o modelo da sessão por um mais leve ou mais capaz |
| `/clear` | Começar uma conversa nova, com o contexto vazio |

#### Passo 5: Coletivar e Analisar Resultados

Após ~3-5 minutos (dependendo da complexidade), colete as variações geradas. No exemplo prático, o resultado foi **três dashboards com identidades completamente distintas**:
1. Dashboard minimalista focado em clareza de dados críticos
2. Variante técnica escura com layout expandido para visualização detalhada  
3. Estilo jornalístico com tipografia forte e hierarquia editorial

## Parte 4: Fluxo de Trabalho Recomendado (Workflow)

### Para Projetos Novos do Zero

```mermaid
graph TD
    A[Iniciar Projeto] --> B{Precisa integrar MCP?}
    B -- Sim --> C[Instalar com claude mcp add]
    B -- Não --> D[Usar CLAUDE.md padrão]
    C & D --> E[Modo Planejamento: Criar Plano Detalhado]
    E --> F{Requer Design Visual?}
    F -- Sim --> G[Ativar Skill + 3 Sub-agentes Paralelos]
    F -- Não --> H[Código sequencial normal]
    G --> I[Aprovar/Refinar Designs]
    H & I --> J[Execução Automática Final]
```

### Checklist de Configuração Inicial

- [ ] Assinatura paga do Claude ou conta no Console ativa
- [ ] `CLAUDE.md` configurado com preferências globais (se necessário)
- [ ] MCPs necessários instalados e testados (`claude mcp list`)
- [ ] Skills salvas em `~/.claude/skills` ou no projeto
- [ ] Modo de operação escolhido: Planejamento → Aprovação → Auto (recomendado)

## Solução de Problemas Comuns

### Sub-Agente não está seguindo a Skill instalada?

**Causa provável:** A `description` não deixa claro quando usar a skill\
**Solução rápida:** Confira com `/skills` se ela aparece na lista e cite o nome dela no pedido.

### MCP está dando erro de conexão?

**Causa provável:** O login expirou ou o endereço mudou\
**Solução rápida:**
- Ver a situação com `claude mcp list`
- Refazer o login no Claude Code com `/mcp`

### Contexto ficando gigante e lento?

**Sintoma:** Tempo de resposta aumenta >30%, tokens usados por interação crescem exponencialmente\
**Solução rápida:**

```text
/compact mantenha só as decisões e o que falta fazer
```

O comando `/context` mostra o que está ocupando espaço.

## Tópicos Relacionados

- **Documentação oficial:** [MCP](https://code.claude.com/docs/en/mcp), [skills](https://code.claude.com/docs/en/skills), [sub-agentes](https://code.claude.com/docs/en/sub-agents) e [comandos](https://code.claude.com/docs/en/commands)
- **Community Skills Repository:** awesome-claude-skills no GitHub  
- **Sub-Agent Patterns:** Padrões de paralelismo para complexidade escalável em produção real
- Este guia é baseado na demonstração prática da [Claude Code MasterClass - Do ZERO ao EXPERT em 30 minutos](https://www.youtube.com/watch?v=CDrPw6vvxwc)
- [O Guia Completo do Claude em 2026: Os 5 Níveis de Uso (Iniciante ao Avançado) - YouTube](https://www.youtube.com/watch?v=R8zzSZTXzb4)
