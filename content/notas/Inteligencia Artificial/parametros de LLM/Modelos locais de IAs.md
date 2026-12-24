---
title: "Modelos locais de IA"
aliases:
  - notas/inteligencia-artificial/modelos-locais-de-ias
date: 2026-12-23
tags:
  - inteligencia-artificial/ollama
  - inteligencia-artificial/llm
description: "Como rodar um modelo de IA no próprio computador, escolher o tamanho certo para a sua máquina e saber quando a nuvem é melhor."
---

> [!abstract] Resumo
> Um **modelo local** é uma IA que roda no seu computador, sem internet e sem pagar por uso. Vamos conversar com um, escolher o tamanho que cabe na sua máquina e entender o que se perde em relação à nuvem.

## Uma conversa sem internet

Com o [[Ollama local|Ollama]] instalado, abra o terminal e rode:

```shell
ollama run qwen3.5:4b "Explique em duas frases o que é uma variável em Python."
```

Na primeira vez, o Ollama baixa o modelo (3,3 GB). Depois, a resposta sai do seu próprio computador.

> [!question] Preveja
> Desligue o Wi-Fi e repita o comando. Funciona? E se você trocar por um modelo que nunca usou?

> [!success]- Resposta
> O `qwen3.5:4b` funciona, porque já está no seu disco. O modelo novo falha, porque ainda precisa ser baixado.

## O que é um modelo de linguagem

> [!info] Modelo de linguagem
> É um programa treinado com muito texto para prever a continuação mais provável de uma frase. De previsão em previsão, ele responde, resume, traduz e escreve código.

O nome do modelo já traz informação. Em `qwen3.5:4b`:

| Parte | Significado |
| --- | --- |
| `qwen3.5` | a família e a versão |
| `4b` | cerca de 4 bilhões de **parâmetros**, os números ajustados no treinamento |

Em geral, dentro da mesma família, mais parâmetros trazem respostas melhores e exigem mais memória.

## Qual modelo cabe no meu computador?

O modelo inteiro precisa caber na memória, de preferência na da placa de vídeo. Use o tamanho do download como **mínimo** e deixe uma folga para a conversa e para os outros programas.

| Modelo | Quem fez | Download | Bom para |
| --- | --- | --- | --- |
| `gemma3:1b` | Google | 0,8 GB | testar em computador fraco |
| `llama3.2:3b` | Meta | 2,0 GB | conversa e resumo |
| `qwen3.5:4b` | Alibaba | 3,3 GB | uso geral, com imagens |
| `qwen2.5-coder:7b` | Alibaba | 4,7 GB | programação |
| `deepseek-r1:8b` | DeepSeek | 5,2 GB | raciocínio passo a passo |
| `gpt-oss:20b` | OpenAI | 14 GB | raciocínio e agentes, em máquina forte |

> [!tip] Por onde começar
> Escolha o menor modelo que resolve a sua tarefa. Se a resposta não servir, suba um degrau. Para calcular melhor, veja [[Modelo de IA Ideal para o seu Hardware]].

Estes comandos ajudam a administrar o que você baixou:

| Comando | Para que serve |
| --- | --- |
| `ollama list` | ver os modelos baixados e o tamanho de cada um |
| `ollama ps` | ver o que está na memória e se usa a placa de vídeo |
| `ollama show qwen3.5:4b` | ver parâmetros, contexto e capacidades |
| `ollama rm qwen3.5:4b` | apagar o modelo e liberar o disco |

## Do terminal para uma tela

O Ollama é o motor. Por cima dele, você escolhe como conversar:

| Quero... | Use |
| --- | --- |
| um chat no navegador | [[Open WebUI]] |
| um aplicativo pronto para instalar | [Msty Studio](https://msty.ai/studio) ou [[Gpt4all\|GPT4All]] |
| ajuda dentro do VS Code | [Continue](https://docs.continue.dev/guides/ollama-guide) |
| criar o meu próprio chat | [[Chatbot com IA local]] |
| montar uma equipe de agentes | [[Instalando Crewia\|CrewAI]] |

## Local ou nuvem?

| Critério | Modelo local | Modelo na nuvem |
| --- | --- | --- |
| Privacidade | o texto não precisa sair do computador | o texto vai para a empresa |
| Custo | o computador e a energia | assinatura ou preço por uso |
| Internet | só para baixar | sempre |
| Qualidade | limitada pela sua máquina | acesso aos modelos maiores |
| Velocidade | depende da sua placa de vídeo | costuma ser alta em qualquer computador |

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Local não quer dizer correto.** Modelo pequeno inventa fatos com a mesma segurança de um grande. Confira o que importa.
> - **Local não quer dizer sempre privado.** No Ollama, os modelos com `cloud` no nome rodam em servidores da empresa.
> - **"De graça" tem limite.** Não há mensalidade, mas o modelo ocupa disco, memória e energia.
> - **Leia a licença** antes de usar em um produto. Cada família tem a sua, e nem todas são livres para qualquer uso.
> - **Quando não usar:** se a tarefa exige a melhor qualidade e não envolve dados sigilosos, a nuvem costuma dar menos trabalho.

> [!warning] Conferir atualização
> Modelos e tamanhos conferidos na biblioteca do Ollama em 23/12/2026. Surgem modelos novos todo mês; o modo de escolher muda bem menos do que a lista.

## Pratique

- [ ] Baixe dois modelos da tabela que caibam no seu computador.
- [ ] Faça a mesma pergunta aos dois e anote qual respondeu melhor e qual foi mais rápido.
- [ ] Pergunte algo que você domina e procure um erro na resposta.
- [ ] Com o modelo carregado, rode `ollama ps` e veja se ele usa a placa de vídeo (`GPU`) ou o processador (`CPU`).

## Conexões

- **Instalar o motor:** [[Ollama local]]
- **Escolher pelo hardware:** [[Modelo de IA Ideal para o seu Hardware]]
- **Perguntar melhor:** [[engenharia de prompt|Engenharia de prompt]]

## Referências

- [Biblioteca de modelos do Ollama](https://ollama.com/library)
- [Ollama no GitHub](https://github.com/ollama/ollama)
- [Modelos de linguagem de grande escala (Wikipédia)](https://pt.wikipedia.org/wiki/Modelos_de_linguagem_de_grande_escala)
