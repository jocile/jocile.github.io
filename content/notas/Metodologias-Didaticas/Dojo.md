---
title: "Coding Dojo: programar em grupo, uma dupla por vez"
description: "Como conduzir um Coding Dojo em sala de aula, com roteiro de tempo, papéis, um desafio pronto e os cuidados de mediação."
date: 2026-10-12
draft: false
updated: 2026-12-28
tags:
  - didatica
  - metodologias-ativas
  - programacao
source: https://cubus.oitcinterfor.org/dojo/#title-single
created: 2026-03-14
Parent: "[[Metodologias ativas]]"
Friend: "[[Acao-reflexao-segunda-acao]]"
Challenger: "[[Aula expositiva]]"
Child: "[[Python e TDD]]"
---

> [!abstract] Resumo
> No **Coding Dojo**, a turma resolve um problema de programação em conjunto: uma dupla no teclado, todos acompanhando e uma troca a cada poucos minutos. Aqui está um roteiro de 90 minutos, com desafio pronto para a primeira sessão.

O nome vem das artes marciais: o *dojo* é o local de treino. O objetivo não é só terminar o desafio, mas aprender com o **processo**, em um ambiente onde errar é seguro.

## Um desafio pronto

Projete o enunciado e os testes. A turma escreve só a função:

> [!todo] O caixa do mini-banco
> Escrevam `pode_sacar(saldo, valor)`. Ela devolve `True` quando o saque é permitido e `False` quando não é. Os quatro testes precisam passar.

```python
def pode_sacar(saldo, valor):
    return None  # a turma escreve aqui


assert pode_sacar(500, 100) is True
assert pode_sacar(500, 500) is True
assert pode_sacar(500, 600) is False
assert pode_sacar(500, -50) is False
print("Todos os testes passaram!")
```

Do jeito que está, o primeiro `assert` falha com `AssertionError`. A cada rodada, a dupla faz **mais um teste** passar.

> [!success]- Uma solução possível
> ```python
> def pode_sacar(saldo, valor):
>     return 0 < valor <= saldo
> ```
> Mostre só depois da retrospectiva. Uma solução com três `if` também está certa e rende uma boa conversa sobre refatoração.

## Roteiro de 90 minutos

```mermaid
timeline TD
    title Uma sessão de Coding Dojo
    section Preparar
        10 min : Apresentar o desafio e as regras
    section Programar
        25 min : Rodadas de 5 a 7 minutos, com troca de dupla
        10 min : Pausa para comentar o caminho
        25 min : Novas rodadas
    section Refletir
        20 min : Retrospectiva com a turma toda
```

## Quem faz o quê

| Papel | Responsabilidade |
| --- | --- |
| **Piloto** | digita e pensa em voz alta, explicando a lógica |
| **Copiloto** | apoia o piloto, sugere melhorias e mantém o foco |
| **Plateia** | acompanha, anota dúvidas e ideias, e entra na próxima troca |
| **Professor** | media com perguntas; não entrega a solução |

Quando o alarme toca, o piloto volta para a plateia, o copiloto vira piloto e alguém da plateia vira copiloto.

> [!info] Dois formatos
> - **Randori:** o descrito aqui, com a dupla trocando a cada rodada.
> - **Kata preparado:** uma pessoa mostra, do zero, uma solução que já treinou, e a turma pergunta. Serve bem para a primeira sessão de uma turma tímida.

## Como mediar

- **Se o grupo travar, pergunte:** "O que acontece se mudarmos este laço?"
- **Use o erro:** uma mensagem de erro na tela é a chance de explicar o conceito por trás dela.
- **Garanta a vez de todos:** quem sabe menos também pilota, com um copiloto que ajude sem tomar o teclado.

> [!question]- Perguntas para a retrospectiva
> - O que aprendemos?
> - Qual foi a maior dificuldade?
> - Como a solução poderia ser refatorada?
> - O que mudamos no próximo dojo?

> [!tip]- O que preparar
> - **Presencial:** um computador, projetor e cadeiras em semicírculo.
> - **Online:** videoconferência e um editor compartilhado, como o Live Share do VS Code ou o Replit.
> - **Tempo:** de 60 a 120 minutos.

> [!tip]- O que observar (CHAV)
> - **Conhecimento:** sintaxe, lógica de programação e padrões de projeto.
> - **Habilidade:** escrever código limpo, depurar e usar versionamento.
> - **Atitude:** colaborar, escutar e persistir diante do erro.
> - **Valores:** ética, compartilhar o que sabe e respeitar ideias diferentes.

## Armadilhas

> [!warning] Cuidado
> - **Plateia passiva.** Com mais de 10 pessoas, poucos chegam ao teclado. Divida em grupos ou dê uma tarefa a quem assiste, como anotar um erro e uma dúvida.
> - **Silêncio ou palpite?** Aqui, a plateia guarda as críticas para a retrospectiva, para proteger quem está no teclado. O [site do Coding Dojo](https://codingdojo.org/practices/RandoriKata/) aceita sugestões durante a rodada, de preferência quando os testes estão passando. Combine a regra antes.
> - **Desafio grande demais.** Se nada fica pronto, a turma sai frustrada. Escolha algo que caiba em 50 minutos.
> - **Nota individual.** O resultado é do grupo. Para avaliar cada aluno, use outra atividade.

## Pratique

- [ ] Resolva o desafio sozinho e marque o tempo.
- [ ] Escreva dois testes a mais, como o saque de valor zero.
- [ ] Marque uma sessão de 60 minutos e anote uma coisa para mudar na próxima.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **aprende-se mais programando em grupo, com o erro à vista, do que recebendo a solução pronta.**

- ⬆️ **De onde vem:** [[Metodologias ativas]], que põem o aluno para agir e o professor para mediar
- ⬅️ **Apoia:** [[Acao-reflexao-segunda-acao|Ação-reflexão-ação]], o ciclo que as rodadas e a retrospectiva repetem
- ➡️ **Contesta:** [[Aula expositiva]], que cobre muito mais conteúdo no mesmo tempo
- ⬇️ **Leva a:** [[Python e TDD]], porque escrever o teste antes do código é a base das rodadas

## Referências

- [O que é um Coding Dojo (em inglês)](https://codingdojo.org/WhatIsCodingDojo)
- [Dojo na Plataforma Cubus](https://web.archive.org/web/20260616152824/https://cubus.oitcinterfor.org/dojo/), do Senac e da OIT/Cinterfor (cópia arquivada: o site não abriu em 28/12/2026)
- Sato, D.; Corbucci, H.; Bravo, M. *Coding Dojo: an environment for learning and sharing agile practices.*
- Bossavit, L.; Gaillot, E. *The Coder's Dojo: a different way to teach and learn programming.*
