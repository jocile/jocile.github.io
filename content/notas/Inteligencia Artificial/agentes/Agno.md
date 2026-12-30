---
title: "Agno: contexto, memória e times de agentes"
date: 2026-12-30
draft: false
tags:
  - inteligencia-artificial/agentes
  - inteligencia-artificial/engenharia-de-contexto
description: "Como o Agno usa storage, memory, RAG e team para montar o contexto de um agente em Python, e quando um agente só resolve."
Parent: "[[Engenharia de contexto]]"
Friend: "[[Langchain]]"
Challenger: "[[Crewia]]"
Child: "[[RAG - Retrieval Augmented Generation]]"
---

> [!abstract] Resumo
> O **Agno** é um framework em Python para criar agentes de IA. Aqui montamos um atendente de confeitaria que lembra da conversa e da cliente, e aprendemos a decidir entre um agente e um time.

## Um atendente que lembra

Instale com `pip install agno openai "sqlalchemy[asyncio]"` e guarde a chave na variável de ambiente `OPENAI_API_KEY`.

> [!warning] Cuide da chave e do custo
> Nunca escreva a chave no código e inclua o `.env` no `.gitignore`. Cada pergunta ao modelo pode ser cobrada.

```python
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat


def consultar_preco(produto: str) -> str:
    """Consulta o preço, em reais, de um produto da confeitaria pelo nome."""
    precos = {"bolo de cenoura": 60.0, "brigadeiro": 2.5}
    if produto.lower() not in precos:
        return "Produto não encontrado."
    return f"{produto}: R$ {precos[produto.lower()]:.2f}"


agente = Agent(
    model=OpenAIChat(id="gpt-4.1-mini"),    # troque pelo modelo que você usa
    tools=[consultar_preco],
    instructions="Você atende clientes de uma confeitaria.",
    db=SqliteDb(db_file="confeitaria.db"),  # storage: guarda as conversas
    add_history_to_context=True,            # envia o histórico ao modelo
    num_history_runs=3,                     # só as 3 últimas interações
    update_memory_on_run=True,              # memory: guarda fatos da pessoa
)

agente.print_response("Prefiro bolo pouco doce. Quanto custa o bolo de cenoura?",
                      user_id="ana", session_id="conversa-1")
agente.print_response("Que produto eu consultei?",
                      user_id="ana", session_id="conversa-1")
agente.print_response("O que você já sabe sobre mim?",
                      user_id="ana", session_id="conversa-2")
```

**Preveja antes de rodar:** na terceira pergunta, a conversa é nova. O agente ainda sabe do bolo pouco doce? E do preço consultado?

> [!success]- Resposta
> Ele recebe a **preferência**, porque a memória acompanha o `user_id`. O histórico com o preço não vai junto, porque pertence à `conversa-1`.

## Tudo termina no contexto

O modelo não lembra de nada: ele só lê o que enviamos a cada chamada. Isso é o **contexto**, e cada recurso coloca nele uma parte diferente.

```mermaid
flowchart TD
    accTitle: O que forma o contexto de um agente
    accDescr: Storage, memory, RAG e tools enviam informações para o contexto, que o modelo lê antes de responder.
    S["💾 Storage<br>a conversa"] --> C
    M["🧠 Memory<br>fatos da pessoa"] --> C
    R["📚 RAG<br>trechos de documentos"] --> C
    T["🔧 Tools<br>dados exatos"] --> C
    C["📋 Contexto"] --> L["🤖 Modelo responde"]
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class C destaque
```

| Recurso | Responde a | Na confeitaria | Identificado por |
| --- | --- | --- | --- |
| **Storage** | o que já dissemos? | "aquele bolo que perguntei" | `session_id` |
| **Memory** | quem é a pessoa? | "prefere bolo pouco doce" | `user_id` |
| **RAG** | o que diz o documento? | regras de encomenda e entrega | busca por semelhança |
| **Tool** | qual é o dado de agora? | preço, estoque, pedido | parâmetros da função |

> [!warning] Memória não é cadastro
> Quem escreve a memória é o modelo, e ele pode errar ou acrescentar detalhes. Preço, pedido e **alergia** ficam no banco de dados, confirmados por uma pessoa.

> [!example]- Acrescentar RAG ao agente
> Instale também `chromadb` e crie um arquivo `regras.txt` com as regras de encomenda.
>
> ```python
> from agno.knowledge.knowledge import Knowledge
> from agno.vectordb.chroma import ChromaDb
>
> regras = Knowledge(
>     vector_db=ChromaDb(collection="regras", path="chroma", persistent_client=True)
> )
> regras.insert(path="regras.txt", skip_if_exists=True)
>
> agente_regras = Agent(
>     model=OpenAIChat(id="gpt-4.1-mini"),
>     knowledge=regras,
>     search_knowledge=True,    # o modelo decide quando buscar
> )
> agente_regras.print_response("Com quantos dias devo encomendar?")
> ```
>
> A opção `add_knowledge_to_context=True` faz a busca **sempre**, antes do modelo. Escolha uma das duas; para usar só ela, passe `search_knowledge=False`.

## Um agente ou um time?

No **time** (`Team`), um líder recebe o pedido e o entrega a especialistas. Esse líder é o **orquestrador**, e também é um modelo: gasta tokens e pode escolher errado.

Em um projeto de estudo, a mesma pergunta sobre um relatório financeiro foi feita aos dois:

| | Um agente | Um time |
| --- | ---: | ---: |
| **Resposta** | correta | a mesma |
| **Buscas pedidas pelo modelo** | 0 | 9 |
| **Tokens** | 11.733 | 427.968 |

Foram **36 vezes** mais tokens. A culpa não é só do time: o especialista insistiu em buscar uma data que não encontrava, e cada busca reenviava os resultados anteriores.

```mermaid
flowchart TD
    accTitle: Como escolher entre agente, workflow e time
    accDescr: Se um agente com tools resolve, use um agente. Se não, use workflow para ordem fixa e team para caminho variável.
    A{"Um agente com<br>tools resolve?"} -->|Sim| B["Agent"]
    A -->|Não| C{"A ordem dos<br>passos é fixa?"}
    C -->|Sim| D["Workflow"]
    C -->|Não| E["Team"]
```

> [!tip] A pergunta útil: quantos escrevem?
> Vários agentes podem **ler e opinar**, como em uma pesquisa ampla ou na revisão de um código. Para **decidir e gravar**, deixe um só: se um promete a entrega para sábado e outro calcula o preço para domingo, o pedido sai errado.

> [!example]- Um time que encaminha a pergunta
> ```python
> from agno.team import Team, TeamMode
>
> precos = Agent(name="Preços", role="Informa preços",
>                model=OpenAIChat(id="gpt-4.1-mini"), tools=[consultar_preco])
> encomendas = Agent(name="Encomendas", role="Explica as regras de encomenda",
>                    model=OpenAIChat(id="gpt-4.1-mini"))
>
> time = Team(
>     name="Confeitaria",
>     model=OpenAIChat(id="gpt-4.1-mini"),
>     members=[precos, encomendas],
>     mode=TeamMode.route,
> )
> time.print_response("Quanto custa o brigadeiro?")
> ```
>
> | Modo | O que o líder faz |
> | --- | --- |
> | `route` | escolhe um especialista, que responde direto |
> | `coordinate` | divide o trabalho e junta as respostas; é o padrão |
> | `broadcast` | manda a mesma tarefa a todos |
> | `tasks` | cria uma lista de tarefas e repete até terminar |

## Armadilhas

- **Tool sem docstring:** o modelo escolhe a função pelo nome, pela docstring e pelos tipos.
- **Número sem unidade:** se a tool devolve `25.28`, o modelo pode inventar a moeda. Devolva `R$ 25.28`.
- **Memória tem custo:** com `update_memory_on_run`, cada pergunta gera pelo menos mais uma chamada ao modelo.
- **Contexto demais:** limite o histórico e a quantidade de chamadas, com `tool_call_limit`.

> [!note]- Tutorial antigo? Confira os nomes
> | Agno 2.0 | Agno 3.3 |
> | --- | --- |
> | `enable_user_memories` | `update_memory_on_run` |
> | `knowledge.add_content` | `knowledge.insert` |
> | `respond_directly=True` | ainda funciona, mas prefira `mode=TeamMode.route` |

## Pratique

- [ ] Rode o exemplo e confira a sua previsão
- [ ] Troque o `user_id` da terceira pergunta para `beto` e explique a diferença
- [ ] Peça um produto que não existe e veja o que o agente responde

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **um agente com o contexto certo vale mais que um time, menos quando o trabalho é só ler e revisar.**

- ⬆️ **De onde vem:** [[Engenharia de contexto]], que trata de escolher o que a IA precisa saber para a tarefa
- ⬅️ **Parecido:** [[Langchain|LangChain]], que monta o mesmo agente com outros nomes, como `thread_id` no lugar de `session_id`
- ➡️ **Contesta:** [[Crewia|CrewAI]], que parte do princípio oposto: vários especialistas resolvem melhor que um agente sozinho
- ⬇️ **Leva a:** [[RAG - Retrieval Augmented Generation|RAG]], o próximo passo quando a resposta está em um documento

> [!note]- Referências
> - [Agentes](https://docs.agno.com/features/sdk/agents), [memória](https://docs.agno.com/features/sdk/memory-and-learning), [conhecimento](https://docs.agno.com/features/sdk/knowledge), [times](https://docs.agno.com/features/sdk/teams) e [workflows](https://docs.agno.com/workflows/overview), na documentação oficial
> - [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents) (2025) e [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) (2026), da Cognition, que passou a aceitar vários agentes quando só um escreve
> - [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), da Anthropic, em que o time venceu o agente único em pesquisas amplas
> - [Criando Agentes com Agno](https://hub.asimov.academy/curso/criando-agentes-com-agno/), curso da Asimov Academy, cujo projeto gerou as medidas de tokens
> - Código conferido em 30/12/2026 com `agno` 3.3.6 e um modelo simulado, sem chamar uma API paga
