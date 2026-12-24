---
title: Harness Engineering
aliases:
  - notas/inteligencia-artificial/harness
date: '2026-08-27'
draft: false
tags:
  - inteligencia-artificial/agentes
  - inteligencia-artificial/engenharia-de-contexto
description: "Harness Engineering é a infraestrutura que envolve um LLM (ferramentas, memória, orquestração e segurança) e transforma um modelo bruto em um agente autônomo e confiável."
---

> [!abstract] Resumo
> _Harness Engineering_ não é sobre treinar modelos. É sobre **construir o arreio** que faz um modelo de linguagem trabalhar com precisão, autonomia e consistência em tarefas do mundo real. Nesta nota rodamos um harness de brinquedo em Python e depois damos nome a cada parte dele.

## Um harness em poucas linhas

O "modelo" abaixo é falso, uma função com `if`, para o código rodar sem chave de API. O que interessa é o que está **em volta** dele. **Preveja antes de rodar:** quantos passos o programa dá até responder?

```python
def modelo_falso(contexto):
    """Faz o papel do LLM: lê o contexto e decide o próximo passo."""
    if "resultado:" not in contexto[-1]:
        return {"ferramenta": "media", "entrada": [7, 8, 9]}
    return {"resposta": f"A média da turma é {contexto[-1].split(': ')[1]}."}


FERRAMENTAS = {"media": lambda notas: sum(notas) / len(notas)}   # tool harness
MAX_PASSOS = 5                                                   # evita loop infinito


def harness(tarefa):
    contexto = ["Regra: responda em português.", tarefa]         # montagem de contexto
    for passo in range(1, MAX_PASSOS + 1):                       # agent loop
        decisao = modelo_falso(contexto)
        print(f"passo {passo}: {decisao}")                       # observabilidade
        if "resposta" in decisao:
            return decisao["resposta"]
        nome = decisao["ferramenta"]
        if nome not in FERRAMENTAS:                              # guardrail
            return f"Ferramenta não permitida: {nome}"
        resultado = FERRAMENTAS[nome](decisao["entrada"])
        contexto.append(f"resultado: {resultado}")
    return "Parei: limite de passos atingido."


print(harness("Qual é a média das notas 7, 8 e 9?"))
```

> [!success]- Resposta
> ```text
> passo 1: {'ferramenta': 'media', 'entrada': [7, 8, 9]}
> passo 2: {'resposta': 'A média da turma é 8.0.'}
> A média da turma é 8.0.
> ```
> São dois passos. No primeiro, o modelo pede a ferramenta; o harness executa e devolve o resultado. No segundo, o modelo responde. O modelo **não calculou nada**: quem executou a conta foi o harness.

## O problema com o "modelo nu"

Quando a maioria das pessoas pensa em Inteligência Artificial generativa, pensa no modelo em si: Claude, GPT, Gemini. O modelo parece ser _tudo_ — ele responde, raciocina, escreve código, analisa documentos. Mas essa visão é incompleta.

Um modelo de linguagem usado diretamente, sem infraestrutura de suporte, é como um especialista brilhante com amnésia: ele possui o conhecimento, mas não tem memória do que foi decidido ontem, não sabe quais ferramentas tem à disposição, não conhece as políticas da empresa e não consegue executar ações no mundo além de gerar texto.

É para resolver esse problema que existe o **Harness Engineering**.

## O que é Harness Engineering?

**Harness Engineering** é o conjunto de infraestrutura, ferramentas, memórias e técnicas de contexto que envolvem um Modelo de Linguagem (LLM) para extrair o máximo de sua eficiência, precisão e previsibilidade.

A escolha do termo _harness_ (arreio, em inglês — o aparato colocado em animais de trabalho para direcioná-los e potencializá-los) é deliberada e precisa. O modelo de IA é o animal: poderoso por natureza, mas sem direção intrínseca. O Harness é o sistema de rédeas, selas e coleiras que transforma esse poder bruto em trabalho útil e controlado.

Uma forma de visualizar a relação é imaginar uma cebola:

- **Miolo:** o modelo de linguagem (Claude, GPT, GLM) — o motor de raciocínio
- **Camadas intermediárias:** ferramentas, memória, contexto, orquestração
- **Camadas externas:** segurança, observabilidade, avaliação contínua

A _Engenharia de Prompt_ trabalha no miolo — na instrução direta ao modelo. O _Harness Engineering_ projeta a cebola inteira.

```mermaid
flowchart TD
    U["Usuário"] --> F["Ferramenta de agente<br>(Cursor, Claude Code, Codex)"]
    F --> C["Montagem de contexto<br>regras, memória, RAG"]
    C --> M["LLM (miolo)<br>raciocínio"]
    M -->|"pede uma ação"| L["Agent loop<br>executa ferramentas"]
    L -->|"devolve o resultado"| M
    M -->|"resposta"| G["Guardrails<br>filtros e políticas"]
    G --> U
    L -.-> O["Observabilidade e evals"]
    O -.->|"melhoria contínua"| C
```

## Anatomia de um Harness

Um Harness de produção é composto por quatro grandes blocos funcionais. Entender cada um é fundamental para construir sistemas de IA que vão além do experimental.

### Definição e controle de interface

É a camada mais visível do Harness — a que define _como_ o agente se apresenta ao mundo e _quem_ pode customizá-lo.

- **User Harness:** A camada de customização exposta ao usuário. Inclui skills (capacidades modulares), rules (restrições de comportamento) e hooks (gatilhos que disparam ações em eventos específicos). É o painel de controle do agente.
- **Tool Harness:** A camada oculta, gerenciada pela plataforma de Agent Coding (Cursor, Claude Code, Codex). Ela abstrai o modelo subjacente e provê as ferramentas de sistema — acesso ao terminal, ao sistema de arquivos, à web.

Ferramentas como Cursor, Claude Code e Codex são, na essência, **implementações de Harness**: elas orquestram diferentes modelos (GPT, Opus, GLM) sob uma mesma arquitetura de suporte, intercambiáveis como motores sob o mesmo chassi.

### Ciclo de execução e orquestração (agent loop)

O coração operacional do Harness. Enquanto o modelo raciocina, o Agent Loop **controla o fluxo**.

O ciclo funciona assim:

1. O modelo recebe uma tarefa e o contexto montado
2. Ele raciocina e identifica a necessidade de usar uma ferramenta (executar um comando, ler um arquivo, buscar na web)
3. O Harness executa a ferramenta e devolve o resultado ao modelo
4. O ciclo se repete até que a tarefa seja concluída ou um critério de parada seja atingido

Esse loop precisa ser projetado com cuidado. Sem controles adequados, um agente pode entrar em recursão infinita, exceder limites de custo ou ficar preso em raciocínios circulares. O Harness gerencia **timeout, profundidade máxima de recursão e condições de saída** — o que separa um protótipo de um sistema confiável.

### Gestão de contexto e memória

Esta é possivelmente a camada mais impactante para a qualidade do agente. Um modelo sem memória adequada repete erros, esquece decisões e perde coerência em tarefas longas.

O Harness resolve isso com uma **arquitetura de memória em camadas**:

|Tipo|O que armazena|Analogia humana|
|---|---|---|
|**Semântica / Usuário**|Preferências, fatos duráveis, contexto histórico|Memória de longo prazo|
|**Episódica**|Linha do tempo de interações anteriores|Diário ou histórico de conversas|
|**Procedural**|Playbooks, diretrizes técnicas, arquivos `.md`|Manual de procedimentos|

Antes de cada inferência, o sistema realiza uma etapa de **Context Assembly**: recupera memórias relevantes via RAG (Retrieval-Augmented Generation), injeta as regras ativas e monta o contexto enriquecido que o modelo receberá. Essa montagem é invisível ao usuário final, mas determina a qualidade de cada resposta.

### Segurança, qualidade e observabilidade

A camada que garante que o agente opere _dentro dos limites esperados_ — tanto em segurança quanto em performance.

- **Guardrails e Policy Checks:** Filtragem de inputs e outputs maliciosos, conformidade com políticas éticas e de negócio. É a diferença entre um agente que recusa uma instrução perigosa e um que a executa sem questionar.
- **Observabilidade:** Monitoramento de logs, rastreamento de custo por token e depuração de falhas. Sem observabilidade, o Harness é uma caixa-preta impossível de melhorar.
- **Evaluation e Self-Improving:** Mecanismos de avaliação (_evals_) que medem a performance do agente contra casos de teste definidos. Permitem detectar regressões e ajustar o sistema para resultados cada vez mais previsíveis.

## Por que isso importa para engenheiros

Já existem harnesses de código aberto, como o [Codex CLI](https://github.com/openai/codex), que podemos ler e adaptar. É um sinal importante: a próxima fronteira não é o modelo em si, mas **a infraestrutura ao redor dele**.

Engenheiros que entendem Harness Engineering conseguem:

- **Construir agentes customizados** com políticas, memórias e ferramentas específicas para o seu domínio
- **Integrar RAG** de forma eficiente, controlando o que entra no contexto e o que fica de fora
- **Auditar e depurar** falhas de agentes com rastreabilidade real, não apenas "tentativa e erro de prompt"
- **Escalar** sistemas de IA com custos e comportamentos previsíveis

## Armadilhas e contrapontos

> [!warning] Quando o harness atrapalha
> - **Harness demais**: para uma pergunta única, um bom prompt resolve. Cada camada acrescenta custo, latência e mais um lugar para falhar.
> - **Contexto inchado**: injetar todas as regras e memórias em toda chamada gasta tokens e pode piorar a resposta. Carregue sob demanda, como fazem as [[Skills]].
> - **Guardrail não é garantia**: filtros reduzem o risco, mas não eliminam. Ação destrutiva (apagar, pagar, publicar) pede confirmação humana.
> - **Harness não conserta modelo fraco**: ele organiza o trabalho, mas o raciocínio continua sendo do modelo.

## Pratique

- [ ] Troque `"media"` por `"apagar"` no `modelo_falso` e veja o guardrail agir.
- [ ] Acrescente a ferramenta `maior_nota` ao dicionário `FERRAMENTAS`.
- [ ] Faça o modelo pedir a ferramenta para sempre e confira se `MAX_PASSOS` interrompe o loop.
- [ ] Liste, em uma ferramenta que você usa, o que é *user harness* e o que é *tool harness*.

## Conclusão

O debate sobre qual modelo é "o melhor" tende a obscurecer o que realmente determina o sucesso de um sistema de IA em produção: a qualidade do Harness.

O modelo é o motor. Um motor potente num chassi mal projetado ainda é um veículo perigoso e ineficiente. O Harness Engineering é a disciplina de construir o chassi certo, e dominá-la é o que separa protótipos impressionantes de sistemas profissionais confiáveis.

## Conexões

- [[Engenharia de contexto]]: como montar o que o modelo recebe.
- [[RAG - Retrieval Augmented Generation]]: a busca que alimenta o contexto.
- [[engenharia de prompt]]: a instrução direta ao modelo, o miolo da cebola.
- [[Rules]] e [[Skills]]: as peças do *user harness*.
- [[Model Context Protocol]]: um padrão para conectar ferramentas ao agente.

## Fontes

- [Harness Engineering é muito mais que CLAUDE.MD (YouTube, Fernanda Kipper)](https://www.youtube.com/watch?v=FNYA82Fn5m4)
