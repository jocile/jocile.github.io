---
title: "Modelos de ciclo de vida do software"
date: 2026-08-09
updated: 2026-12-30
draft: false
tags:
  - engenharia-de-software/ciclo-de-vida
  - arquitetura
description: "Cascata, modelo em V, prototipagem, incremental, espiral, RAD e ágil: o que muda entre eles e como escolher para o seu projeto."
Parent: "[[Análise Arquitetura e Engenharia]]"
Challenger: "[[Spec Driven Development]]"
Child: "[[Scrum e Kanban na pratica]]"
---

> [!abstract] Resumo
> Todo software passa por requisitos, projeto, código e testes. O **modelo de ciclo de vida** diz em que ordem e quantas vezes. Vamos comparar sete modelos com o mesmo pedido e escolher um para o seu projeto.

## O mesmo pedido, dois caminhos

O **mini-banco** precisa de um extrato. O gerente descreve o que quer, e a equipe tem seis semanas.

| Semana | Em cascata | Em incrementos |
| ---: | --- | --- |
| **1** | levanta todos os requisitos | entrega a lista de movimentos |
| **2** | desenha todas as telas | mostra ao gerente, que pede filtro por data |
| **3 e 4** | programa tudo | entrega o filtro |
| **5** | testa tudo | mostra de novo, e ele pede o PDF |
| **6** | mostra ao gerente pela primeira vez | entrega o PDF |

> [!question] Preveja
> O gerente só descobre que precisa do filtro quando vê a tela. Em que semana isso acontece em cada caminho?

> [!success]- Resposta
> Em cascata, na **semana 6**, com tudo pronto. Em incrementos, na **semana 2**, quando mudar ainda é barato.

> [!info] Ciclo de vida
> É o caminho do software, da ideia até a manutenção. As atividades são quase as mesmas em todos os modelos. O que muda é **quando o cliente vê algo funcionando**.

## Os sete modelos

| Modelo | Como anda | Combina com | Risco |
| --- | --- | --- | --- |
| **Cascata** | uma fase depois da outra | regras fixas e conhecidas | erro descoberto só no fim |
| **Em V** | cascata com um teste planejado para cada fase | sistemas em que falhar é grave | mudança custa caro |
| **Prototipagem** | um rascunho da tela antes do sistema | cliente que não sabe explicar | o rascunho virar produto |
| **Iterativo e incremental** | partes prontas, uma por vez | a maioria dos projetos | partes que não se encaixam |
| **Espiral** | voltas que começam pelo maior risco | projeto grande e incerto | exige quem saiba avaliar risco |
| **RAD** | componentes prontos e ciclos curtos | sistema de cadastro com prazo apertado | depender da ferramenta |
| **Ágil** | entregas curtas com retorno do cliente | requisitos que mudam | cliente ausente |

RUP e XP, que aparecem no mapa abaixo, são **processos** iterativos: o primeiro com mais documentos, o segundo com mais testes e programação em dupla.

> [!example]- Mapa com as etapas de cada modelo
> ![[Diagrama Modelagem de projetos de software.excalidraw]]

## Qual escolher?

As perguntas são uma regra prática, não uma norma:

```mermaid
flowchart TD
    accTitle: Como escolher o modelo de ciclo de vida
    accDescr: Se os requisitos não vão mudar, use cascata, ou o modelo em V quando uma falha for grave. Se podem mudar e o cliente não sabe explicar o que quer, comece por um protótipo. Se sabe, siga em incrementos ou com um método ágil.
    A{"Os requisitos<br>podem mudar?"}
    A -->|Não| B{"Uma falha<br>é grave?"}
    B -->|Sim| V["Modelo em V"]
    B -->|Não| C["Cascata"]
    A -->|Sim| D{"O cliente sabe<br>explicar o que quer?"}
    D -->|Não| P["Protótipo primeiro"]
    D -->|Sim| I["Incremental ou ágil"]
    P --> I
```

> [!warning] Armadilhas
> - **"Cascata é ultrapassada."** Ela ainda funciona quando a regra não muda, como em um cálculo definido por lei.
> - **"Ágil não tem documento."** O manifesto valoriza **mais** o software funcionando, mas não joga a documentação fora.
> - **Incremento que ninguém vê.** Sem mostrar ao cliente, seis entregas valem o mesmo que uma cascata.

> [!quote]- O artigo que virou "cascata" já criticava a cascata
> Em 1970, Winston Royce desenhou as fases em sequência e escreveu, logo abaixo, que fazer assim "é arriscado e convida ao fracasso" (tradução nossa). O motivo: os testes ficam no fim. Ele considerava a ideia boa, desde que o projeto voltasse às fases anteriores e **envolvesse o cliente** desde cedo.

## Pratique

Qual modelo você usaria?

1. Um sistema que calcula um imposto com regra publicada em lei.
2. O aplicativo de uma confeitaria, e a dona "só sabe que quer vender mais".
3. O programa que controla a dose de um equipamento de hospital.

> [!success]- Resposta
> 1. **Cascata:** a regra está escrita e não muda durante o projeto.
> 2. **Protótipo, depois incrementos:** mostre uma tela de pedido e descubra o que ela quer.
> 3. **Modelo em V:** a falha é grave, e cada requisito precisa de um teste.
>
> Outra escolha vale, se você explicar **quando** o cliente vê o resultado.

- [ ] Escrever em uma frase qual modelo o seu projeto atual segue, e em que dia alguém de fora vai vê-lo funcionando.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **quanto mais o pedido pode mudar, mais cedo o cliente precisa ver algo funcionando.**

- ⬆️ **De onde vem:** [[Análise Arquitetura e Engenharia]], que separa quem define, quem projeta e quem constrói
- ➡️ **Contesta:** [[Spec Driven Development]], que com agentes de IA volta a detalhar a especificação antes do código
- ⬇️ **Leva a:** [[Scrum e Kanban na pratica|Scrum e Kanban na prática]], dois jeitos de organizar as entregas curtas

## Referências

- [Managing the Development of Large Software Systems](https://www.praxisframework.org/files/royce1970.pdf), Winston Royce, 1970, em inglês
- [Manifesto para o desenvolvimento ágil de software](https://agilemanifesto.org/iso/ptbr/manifesto.html)
- [Spiral model](https://en.wikipedia.org/wiki/Spiral_model), sobre o modelo de Barry Boehm, em inglês
- O exemplo do mini-banco é inventado.
