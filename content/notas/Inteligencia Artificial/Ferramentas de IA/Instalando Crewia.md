---
title: "Instalando o CrewAI"
tags:
  - inteligencia-artificial/ferramentas
  - inteligencia-artificial/agentes
  - python
description: "Como instalar o CrewAI com uv, rodar o primeiro agente com um modelo local e resolver os erros mais comuns."
---

> [!abstract] Resumo
> Vamos preparar um projeto com o **CrewAI** e colocar um agente para responder usando um modelo que roda no seu computador, sem chave de API e sem custo por uso. No fim, você também saberá trocar para um modelo na nuvem.

## Seu primeiro agente

Você precisa de duas ferramentas instaladas:

- o [uv](https://docs.astral.sh/uv/getting-started/installation/), que cuida do Python, do ambiente virtual e dos pacotes;
- o [[Ollama local|Ollama]], que executa o modelo.

Crie o projeto e baixe um modelo pequeno (3,3 GB):

```shell
uv init equipe-estudos --python 3.12
cd equipe-estudos
uv add crewai
ollama pull qwen3.5:4b
```

Dentro da pasta `equipe-estudos`, crie o arquivo `main.py`:

```python
from crewai import LLM, Agent, Crew, Task

modelo = LLM(model="ollama/qwen3.5:4b", base_url="http://localhost:11434")

professor = Agent(
    role="Professor de Python",
    goal="Explicar conceitos para iniciantes em português do Brasil",
    backstory="Você ensina turmas técnicas e usa exemplos do dia a dia.",
    llm=modelo,
)

explicar = Task(
    description="Explique o que é {conceito} em Python.",
    expected_output="Três frases curtas e um exemplo de código.",
    agent=professor,
)

equipe = Crew(agents=[professor], tasks=[explicar])
resultado = equipe.kickoff(inputs={"conceito": "uma lista"})
print(resultado.raw)
```

> [!question] Preveja antes de rodar
> O que aparece no lugar de `{conceito}`? E, se você rodar duas vezes, a resposta será igual?

```shell
uv run main.py
```

> [!success]- Resposta
> O `{conceito}` vira "uma lista", o valor enviado em `inputs`. O texto muda a cada execução, porque o modelo gera a resposta na hora. Em um dos nossos testes, o exemplo de código foi este:
>
> ```python
> cores = ["vermelho", "azul", "verde"]
> print(cores[1])
> ```
>
> A primeira execução pode levar alguns minutos, porque o modelo ainda precisa ser carregado na memória.

## O que cada parte faz

> [!info] Crew
> **Crew** é "equipe" em inglês. O CrewAI organiza o trabalho como em uma empresa: pessoas com cargos recebem tarefas com um resultado esperado.

| Parte | Pergunta que ela responde | No exemplo |
| --- | --- | --- |
| `LLM` | qual modelo pensa? | `qwen3.5:4b`, no Ollama |
| `Agent` | quem faz? | o professor de Python |
| `Task` | o que fazer e como é a entrega? | explicar, em três frases e um código |
| `Crew` | quem trabalha junto? | uma equipe de uma pessoa só |
| `kickoff` | quando começa? | ao rodar o arquivo |

Os conceitos estão explicados com calma em [[Crewia|CrewAI]].

## Usando um modelo na nuvem

Se o computador não aguenta um modelo local, use um provedor pago, como OpenAI, Anthropic ou Google. Ele entrega uma **chave de API**, que funciona como a senha da sua conta.

Primeiro, abra o `.gitignore` e acrescente esta linha:

```text
.env
```

Depois, crie o arquivo `.env` na pasta do projeto:

```text
OPENAI_API_KEY=cole-sua-chave-aqui
```

Por fim, troque a linha do modelo, usando um nome da lista do seu provedor:

```python
modelo = LLM(model="openai/nome-do-modelo")
```

O CrewAI lê o `.env` sozinho.

> [!warning] O `.gitignore` do uv não inclui o `.env`
> Sem aquela linha, um `git add .` leva a sua chave para o GitHub, e outra pessoa pode gastar na sua conta. Se isso acontecer, apagar o arquivo não basta, porque ele continua no histórico: **cancele a chave** no site do provedor e crie outra.

## Quando dá erro

Leia a **última linha** da mensagem. Provocamos estes erros de propósito:

| Final da mensagem | O que aconteceu | Como resolver |
| --- | --- | --- |
| `Failed to connect to OpenAI API` | o Ollama está parado | abra o Ollama e teste <http://localhost:11434> |
| `model '...' not found` | o modelo não foi baixado, ou o nome está errado | confira com `ollama list` |
| `OPENAI_API_KEY is required` | falta a chave | confira o nome e o local do arquivo `.env` |

> [!question] Por que o primeiro erro fala em OpenAI, se usamos o Ollama?
> Pense em como os programas conversam entre si.

> [!success]- Resposta
> O Ollama aceita pedidos no mesmo formato da API da OpenAI, e o CrewAI usa o mesmo código para os dois. A mensagem confunde, mas o problema está no seu computador.

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Versão do Python.** O CrewAI aceita do 3.10 ao 3.13. Por isso fixamos `--python 3.12` ao criar o projeto.
> - **Tutoriais antigos** instalam com `pip` e mostram os arquivos `agents.yaml` e `tasks.yaml`. Hoje o comando `crewai create crew` faz perguntas no terminal e gera arquivos JSONC; o formato antigo pede a opção `--classic`.
> - **Modelo pequeno erra.** Confira o que ele escreve antes de usar em aula ou em um trabalho.
> - **Cada agente consome tempo ou dinheiro.** Mais agentes significam mais chamadas ao modelo.
> - **Precisa mesmo de uma equipe?** Para uma pergunta só, um bom [[Prompts|prompt]] resolve. O CrewAI compensa quando há etapas com papéis diferentes, como pesquisar, escrever e revisar.

> [!warning] Conferir atualização
> Testado em 23/12/2026 com CrewAI 1.15.54, uv 0.13 e Python 3.12, no Windows. O CrewAI muda rápido; se algo falhar, confira a documentação.

## Pratique

- [ ] Troque o conceito para `"um dicionário"` e rode de novo.
- [ ] Mude o `expected_output` para pedir uma analogia com uma confeitaria.
- [ ] Pare o Ollama, rode o programa e encontre a mensagem na tabela de erros.
- [ ] Acrescente um segundo agente, que cria duas perguntas sobre a explicação do professor.

> [!success]- Uma solução para o segundo agente
> Coloque este trecho no lugar das três últimas linhas do `main.py`:
>
> ```python
> avaliador = Agent(
>     role="Avaliador",
>     goal="Criar perguntas curtas sobre o texto recebido",
>     backstory="Você prepara exercícios para turmas iniciantes.",
>     llm=modelo,
> )
>
> perguntar = Task(
>     description="Crie duas perguntas sobre a explicação anterior.",
>     expected_output="Duas perguntas numeradas, sem as respostas.",
>     agent=avaliador,
> )
>
> equipe = Crew(agents=[professor, avaliador], tasks=[explicar, perguntar])
> resultado = equipe.kickoff(inputs={"conceito": "uma lista"})
> print(resultado.raw)
> ```
>
> As tarefas rodam na ordem da lista, e a segunda recebe o resultado da primeira. O `print` mostra só a entrega final, isto é, as perguntas.

## Conexões

- **Antes desta:** [[Crewia|CrewAI]] e [[Ollama local]]
- **Qual modelo escolher:** [[Modelos locais de IAs]]
- **Sobre agentes:** [[agentes de ia|Agentes de IA]]
- **Para continuar:** [[Cursos de Inteligência Artificial]]

## Referências

- [Instalação do CrewAI (documentação oficial)](https://docs.crewai.com/pt-BR/installation)
- [Modelos no CrewAI (em inglês)](https://docs.crewai.com/en/concepts/llms)
- [Curso Instalação e Configuração do CrewAI, da DIO](https://github.com/digitalinnovationone/instalacao-configuracao-crewai)
