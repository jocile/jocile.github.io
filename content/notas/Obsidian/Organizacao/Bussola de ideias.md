---
title: "Bússola de ideias"
date: 2026-12-26
draft: false
tags:
  - metodo
  - metodo/mapa-mental
aliases:
  - notas/obsidian/bussola-de-ideias
Parent: "[[Zettelkasten]]"
Friend: "[[Ligar ideias]]"
Challenger: "[[Diagramas Mermaid]]"
Child: "[[K-Plex]]"
description: "Quatro perguntas para examinar uma ideia: de onde vem, aonde leva, o que a apoia e o que a contesta ou falta nela."
---

> [!abstract] Resumo
> A **bússola de ideias** põe uma ideia no centro e faz quatro perguntas em volta dela. Em poucos minutos, você enxerga a origem, as consequências, os apoios e os **contrapontos**.

## Veja funcionando

A ideia no centro é "a aula expositiva funciona". Cada lado responde a uma pergunta:

```mermaid
block-beta
    columns 3
    space norte["DE ONDE VEM?<br><br>Ensinar muito em pouco tempo"] space
    oeste["O QUE APOIA?<br><br>Organiza conteúdo complexo"] ideia(["A aula expositiva funciona"]) leste["O QUE CONTESTA OU FALTA?<br><br>Pode limitar a participação"]
    space sul["AONDE LEVA?<br><br>Expor em blocos curtos, com perguntas"] space
    norte --> ideia
    ideia --> sul
    classDef centro fill:#e9ecef,stroke:#495057,color:#212529,stroke-width:3px
    classDef origem fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    classDef apoio fill:#dcefdc,stroke:#3d7a45,color:#14331a,stroke-width:2px
    classDef contra fill:#f9dcdc,stroke:#a33a3a,color:#3f1010,stroke-width:2px
    classDef destino fill:#f6ead2,stroke:#a8742a,color:#3d2a0c,stroke-width:2px
    class ideia centro
    class norte origem
    class oeste apoio
    class leste contra
    class sul destino
```

O lado direito mudou a conclusão. Sem ele, a resposta seria "dar aula expositiva"; com ele, virou "expor em blocos curtos, com perguntas".

## As quatro perguntas

| Lado         | Pergunta                  | Ajuda a achar                                   |
| ------------ | ------------------------- | ----------------------------------------------- |
| ⬆️ **Norte** | De onde vem?              | Origem, causa, assunto maior                    |
| ⬇️ **Sul**   | Aonde leva?               | Consequência, exemplo, próximo passo            |
| ⬅️ **Oeste** | O que apoia ou se parece? | Evidência, ideia vizinha                        |
| ➡️ **Leste** | O que contesta ou falta?  | Objeção, alternativa, o que falta para melhorar |

> [!info] A diferença para o mapa mental
> No **mapa mental**, o ramo diz só que uma coisa faz parte da outra. Na bússola, **a posição já tem sentido**: o que está à direita sempre desafia a ideia.

Não é preciso responder aos quatro lados. Comece pelo que mais animar você; os outros podem ficar para depois.

## Quando usar

- **Use** em ideias que se discutem: uma metodologia, uma escolha técnica, uma interpretação.
- **Não use** em assunto sem controvérsia, como tipos de dados em Python. O leste ficaria forçado; uma árvore explica melhor.

> [!warning] Armadilhas
>
> - **Leste vazio** pode ser sinal de que você ainda não questionou a ideia.
> - **Contraponto fraco** não vale. Escreva a objeção como a escreveria quem discorda de você.
> - **Tópico no centro** trava as perguntas. "Aula expositiva" é um tópico; "a aula expositiva funciona" é uma ideia.

## Em grupo, na aula

Em grupo, a bússola rende mais, porque cada pessoa lembra de algo diferente.

> [!example]- Roteiro de 20 minutos
>
> 1. **Escreva a ideia** no centro do quadro. A oficina das autoras usou "escrever é pensar no papel".
> 2. **Comece pelo oeste**, o que se parece. É o lado mais fácil e solta a turma.
> 3. **Siga para o norte e o leste**, com 4 minutos em cada um. Anote tudo, sem julgar.
> 4. **Termine no sul:** o que fazemos com isso?
> 5. **Escolha uma ideia** do quadro para virar texto ou projeto.

## Pratique

- [ ] Escreva no centro de uma folha uma afirmação sua, como "devo aprender Python primeiro".
- [ ] Responda às quatro perguntas com uma frase cada.
- [ ] Dê atenção ao leste, que costuma ser o mais difícil.
- [ ] Reescreva a afirmação do centro. Ela mudou?

> [!success]- Um exemplo de resposta
>
> - **Norte:** quero trabalhar com dados e automação.
> - **Oeste:** a sintaxe é simples, e há muito material para iniciantes.
> - **Leste:** para criar páginas web interativas, vou precisar de JavaScript.
> - **Sul:** fazer um projeto pequeno em Python.
> - **A ideia reescrita:** "devo aprender Python primeiro, _se_ meu objetivo for dados e automação".

## Conexões

A ideia no centro desta nota: **a posição de uma ligação deve dizer o que ela significa.**

- ⬆️ **De onde vem:** [[Zettelkasten|O método Zettelkasten]], em que toda ligação precisa de um motivo
- ⬅️ **Apoia:** [[Ligar ideias|Como ligar ideias]], que usa a bússola para ir da anotação ao texto
- ➡️ **Contesta:** [[Diagramas Mermaid]], porque um mapa mental ou uma árvore explica melhor o que não se discute
- ⬇️ **Leva a:** [[K-Plex|K-Plex]], que põe as quatro posições nas notas do Obsidian

As ideias do exemplo estão em [[Aula expositiva]] e [[Metodologias ativas]].

## Referências

- Fei-Ling Tseng: [The essence of the Zettelkasten Method](https://feeei.substack.com/p/the-essence-of-the-zettelkasten-method), texto que apresenta a bússola (em inglês)
- Vicky Zhao e Fei-Ling Tseng: [The Compass of Zettelkasten Thinking](https://www.youtube.com/watch?v=-7r9t9T9Aww), oficina de uma hora com a bússola (em inglês)
- Zettelkasten.de: [Creative technique within the Zettelkasten framework](https://zettelkasten.de/posts/creative-technique-within-zettelkasten-framework/), que a chama de _idea compass_ (em inglês)
