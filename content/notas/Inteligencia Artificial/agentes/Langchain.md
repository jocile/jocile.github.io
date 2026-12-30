---
title: LangChain
aliases:
  - notas/inteligencia-artificial/langchain
date: 2026-08-09
description: "O que é o LangChain 1.0 e como criar um agente em Python com ferramentas, memória, middleware e RAG."
tags:
  - Inteligencia-artificial/Ferramentas
---

> [!abstract] Resumo
> O **LangChain** é um framework para criar aplicações com modelos de linguagem (LLMs). Um **agente** é um modelo que escolhe ferramentas até conseguir responder. No LangChain 1.0, quase tudo se encaixa em uma função: `create_agent`.

O mapa mostra as peças que você combina em volta do agente.

![[Mapa do LangChain.excalidraw]]

## Um agente funcionando

Instale com `pip install langchain langchain-openai` e guarde a chave na variável de ambiente `OPENAI_API_KEY`.

> [!warning] Cuide da chave e do custo
> Nunca escreva a chave no código nem a envie ao GitHub. Cada pergunta ao modelo pode ser cobrada.

Este agente consulta o saldo no nosso **mini-banco**. As peças do mapa aparecem como parâmetros.

```python
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def consultar_saldo(conta: str) -> str:
    """Consulta o saldo de uma conta do mini-banco pelo número."""
    saldos = {"101": 250.0, "102": 80.5}
    return f"Saldo da conta {conta}: R$ {saldos[conta]:.2f}"


agente = create_agent(
    model="openai:gpt-4o-mini",       # troque pelo modelo que você usa
    tools=[consultar_saldo],
    system_prompt="Você atende clientes do mini-banco.",
    checkpointer=InMemorySaver(),
)

conversa = {"configurable": {"thread_id": "ana"}}
pergunta = {"messages": [{"role": "user", "content": "Qual o saldo da conta 101?"}]}
resposta = agente.invoke(pergunta, conversa)
print(resposta["messages"][-1].content)
```

**Preveja antes de rodar:** o que acontece se a pergunta for sobre a conta 999?

> [!success]- Resposta
> A função gera um `KeyError`, porque a conta não existe, e o programa para. Quem resolve isso é o **middleware**, mais abaixo.

## O ciclo do agente

O modelo não executa a ferramenta: ele **pede**, o LangChain executa e devolve o resultado.

```mermaid
flowchart LR
    P[Pergunta] --> M{Modelo decide}
    M -->|precisa de dados| F[Ferramenta]
    F -->|resultado| M
    M -->|já sabe| R[Resposta]
```

O modelo escolhe a ferramenta lendo o **nome**, a **docstring** e os **tipos** dos parâmetros. Uma docstring vaga leva a escolhas erradas.

## Chain ou agente?

| | Chain (LCEL) | Agente |
| --- | --- | --- |
| **Caminho** | fixo, definido por você | o modelo decide |
| **Código** | passos ligados pelo operador pipe | `create_agent(...)` |
| **Use para** | traduzir, resumir, classificar | consultar, comparar, agir |
| **Risco** | pouca flexibilidade | custo e passos imprevisíveis |

## Memória

O **checkpointer** guarda as mensagens, e o **`thread_id`** diz de qual conversa elas são.

```mermaid
flowchart LR
    A["thread_id: ana"] --> C[(Checkpointer)]
    B["thread_id: beto"] --> C
    C --> H1["Histórico da Ana"]
    C --> H2["Histórico do Beto"]
```

| Você quer | Use |
| --- | --- |
| Testar no computador | `InMemorySaver` (some ao fechar o programa) |
| Manter depois de fechar | `SqliteSaver` ou outro banco |
| Encurtar conversa longa | `SummarizationMiddleware` |

## Middleware

É o código que roda **entre** os passos do agente. Aqui, ele transforma o erro em uma mensagem que o modelo consegue entender:

```python
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage


@wrap_tool_call
def tratar_erro(request, handler):
    try:
        return handler(request)
    except Exception as erro:
        return ToolMessage(
            content=f"Erro na ferramenta: {erro!r}. Confira os dados.",
            tool_call_id=request.tool_call["id"],
        )
```

Para usar, acrescente `middleware=[tratar_erro]` ao `create_agent`.

## RAG

O [[RAG - Retrieval Augmented Generation|RAG]] tem dois momentos: preparar os documentos uma vez e buscar neles a cada pergunta.

```mermaid
flowchart TD
    subgraph preparo[Preparar, uma vez]
        D[Documentos] --> S[Dividir em trechos] --> E[Gerar embeddings] --> V[(Banco vetorial)]
    end
    subgraph uso[Responder, a cada pergunta]
        Q[Pergunta] --> B[Buscar trechos parecidos] --> L[Modelo responde com os trechos]
    end
    V --> B
```

> [!warning] RAG não garante resposta certa
> Se a busca trouxer o trecho errado, o modelo responde errado com a mesma segurança. Teste com perguntas de resposta conhecida, inclusive algumas **sem** resposta nos documentos.

## LangChain, CrewAI e Agno

| | [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | [CrewAI](https://docs.crewai.com/en/introduction) | [Agno](https://docs.agno.com/) |
| --- | --- | --- | --- |
| **Ideia central** | um agente e suas peças | uma equipe com papéis e tarefas | agentes, times e fluxos |
| **Peças** | modelo, ferramentas, middleware | Agent, Task, Crew, Flow | Agent, Team, Workflow |
| **Para ir além** | LangGraph controla cada passo | Flows organizam as equipes | AgentOS publica como API |

Os três fazem agentes com ferramentas e memória. Aprenda bem o ciclo em um deles; nos outros, mudam mais os nomes do que a ideia. Veja também [[Agno]], com o mesmo tipo de agente e a comparação com um time, e [[Crewia]].

## Antes e depois da versão 1.0

Muitos tutoriais ainda ensinam a versão antiga. Se encontrar um destes nomes, procure o equivalente atual:

| Nome antigo | Hoje |
| --- | --- |
| `LLMChain`, `SequentialChain`, `RouterChain` | chain com pipe ou `create_agent`; as antigas foram para o pacote `langchain-classic` |
| `create_react_agent` | `create_agent` |
| LangServe | descontinuado desde 2024; para publicar, use uma API sua, como FastAPI, ou a plataforma do LangGraph |

> [!note]- Vocabulário
> - **LLM:** o modelo de linguagem que entende a pergunta e escreve a resposta.
> - **Prompt:** as instruções para o modelo; veja [[engenharia de prompt]].
> - **Mensagens:** `SystemMessage` (instruções), `HumanMessage` (usuário), `AIMessage` (modelo) e `ToolMessage` (resultado da ferramenta).
> - **Streaming:** mostrar a resposta aos poucos, enquanto ela é gerada.
> - **Embeddings:** números que representam o significado de um texto e permitem buscar por semelhança.

> [!tip]- Como planejar a sua aplicação
> 1. **Objetivo:** o que ela deve fazer, em uma frase?
> 2. **Caminho:** os passos são sempre os mesmos? Use uma chain. Dependem da pergunta? Use um agente.
> 3. **Modelo:** comece por um barato e só troque se os testes pedirem.
> 4. **Prompt:** defina papel, tarefa, resultado esperado e formato.
> 5. **Dados e ferramentas:** o que o modelo não sabe e precisa consultar?
> 6. **Testes:** perguntas com resposta conhecida, acompanhando os tokens gastos.

> [!example]- O que dá para fazer
> Chatbots com memória, perguntas sobre documentos, consulta a bancos e planilhas, geração e tradução de textos e automação de tarefas. Veja também [[agentes de ia]] e [[langchain API]].

## Pratique

- [ ] Rode o exemplo e pergunte o saldo da conta 101
- [ ] Pergunte "qual conta eu consultei?" com o mesmo `thread_id` e depois com outro
- [ ] Pergunte pela conta 999, antes e depois de incluir o middleware

> [!note]- Referências
> - [Agentes](https://docs.langchain.com/oss/python/langchain/agents), [ferramentas](https://docs.langchain.com/oss/python/langchain/tools), [memória](https://docs.langchain.com/oss/python/langchain/short-term-memory) e [middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in), na documentação oficial
> - [O que mudou no LangChain 1.0](https://docs.langchain.com/oss/python/releases/langchain-v1)
> - [Agno](https://hub.asimov.academy/blog/agno-agente-de-ia/) e [LangGraph](https://hub.asimov.academy/blog/langgraph/), em português, no blog da Asimov
> - [Guia de migração para a versão 1.0](https://docs.langchain.com/oss/python/migrate/langchain-v1) e [aviso do LangServe](https://github.com/langchain-ai/langserve)
> - [LangChain: crie sua inteligência artificial](https://www.youtube.com/watch?v=7L0MnVu1KEo), em vídeo
> - Estrutura do código conferida em 26/12/2026 com `langchain` 1.7.1 e um modelo simulado, sem chamar uma API paga
