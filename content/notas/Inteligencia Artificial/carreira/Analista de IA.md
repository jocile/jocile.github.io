---
title: Analista de IA
date: '2026-06-07'
draft: false
tags:
- inteligencia-artificial/carreira
- carreira/trabalho-remoto
- carreira/internacional
description: "O analista de IA avalia, corrige e testa respostas de modelos de linguagem, unindo conhecimento de uma área ao treinamento da inteligência artificial."
migrado_de: 11-Analista-de-IA/Analista de IA.md
---

> [!abstract] Resumo
> O **analista de IA** (também chamado de avaliador, treinador de IA ou especialista de domínio) é quem ensina o modelo a responder melhor: compara respostas, reescreve textos e tenta fazer a IA errar de propósito. Nesta nota vemos uma tarefa típica, os perfis procurados e os riscos reais dessa ocupação.

## Uma tarefa de verdade

Antes da definição, vamos ver o trabalho. Um prompt e duas respostas de um modelo:

> **Prompt:** "Explique o que é uma variável em Python para um aluno iniciante."
>
> **Resposta A:** "Variável é um espaço na memória identificado por um nome. Em `nota = 8`, o nome `nota` passa a guardar o valor `8`."
>
> **Resposta B:** "Variáveis são abstrações de referência a objetos no heap gerenciadas pelo interpretador CPython, que usa contagem de referências."

O analista escolhe a melhor e **justifica com critérios**, não com gosto pessoal:

| Critério | Resposta A | Resposta B |
| --- | --- | --- |
| Correção técnica | correta, simplificada | correta |
| Adequação ao público (iniciante) | adequada | inadequada: jargão demais |
| Exemplo concreto | tem (`nota = 8`) | não tem |
| **Escolha** | ✅ | |

É o mesmo raciocínio que usamos ao corrigir uma atividade com rubrica: o critério vem antes da nota.

## O que faz um analista de IA

> [!info] Definição
> Analista de IA é o profissional que produz e avalia dados para treinar e testar modelos de linguagem, garantindo que eles sejam **seguros**, **precisos** e **úteis**.

As tarefas mais comuns:

- **Classificação**: comparar respostas do modelo (como na tabela acima) e escolher a melhor quanto a lógica, tom e precisão.
- **Red teaming** (testes adversariais): tentar induzir a IA ao erro para achar vieses, alucinações e falhas de segurança antes do lançamento.
- **Reescrita**: reescrever a resposta da IA para deixá-la mais clara e alinhada a valores humanos.
- **Análise técnica** (perfis de TI): avaliar código gerado por IA, apontar vulnerabilidades em APIs e criar desafios de algoritmo para testar o raciocínio do modelo.

## Perfis procurados

| Perfil | Foco | Exemplo de tarefa |
| --- | --- | --- |
| Escrita e linguística | gramática, estilo, tradução, adaptação cultural | revisar respostas em **português do Brasil** |
| Técnico (STEM e programação) | código, matemática, ciências | criar um desafio em Python que o modelo erre |
| Conformidade (GRC) | segurança, governança, ética | avaliar se a resposta expõe dados sensíveis |

## Remuneração e seleção

> [!warning] Conferir atualização
> Os números abaixo vêm das fontes usadas na nota original (vídeos e relatos sobre a plataforma [[Alignerr]]) e mudam com frequência. Confira no site da plataforma antes de usar em aula.

- **Valores anunciados**: de cerca de US$ 15 a US$ 150 por hora, com média divulgada em torno de US$ 80. Perfis raros (doutorado, Python sênior) ficam no topo da faixa.
- **Concorrência**: Mercor e DataAnnotation oferecem papéis parecidos; a Alignerr é citada como muito seletiva (taxa de aceitação de cerca de 3%).
- **Seleção** em três filtros:
  1. entrevista automática de 15 minutos com a IA **Zara**, em inglês, sobre o currículo;
  2. testes de domínio **não remunerados** (escrita, programação em Python etc.);
  3. verificação de identidade obrigatória, feita pela Persona.

## Armadilhas e contrapontos

> [!warning] Antes de se animar com o dólar
> - **Fila vazia** (*empty queue*, EQ): o trabalho é por projeto. Dá para passar semanas ou meses sem tarefa depois de aprovado.
> - **Pagamento condicionado**: em muitos projetos só a tarefa aprovada pelo revisor é paga; um erro sutil pode custar a hora inteira.
> - **Sem vínculo**: é trabalho autônomo, sem os direitos de um emprego CLT. Exige disciplina e reserva financeira.
> - **Não é renda garantida**: trate como complemento, não como plano de carreira único.

## Pratique

- [ ] Escolha um prompt da sua área e gere duas respostas em um chatbot.
- [ ] Monte uma rubrica com 3 critérios (correção, público, exemplo) e escolha a melhor.
- [ ] Escreva a justificativa em 3 linhas, como faria numa tarefa de classificação.
- [ ] Traduza para o inglês dois itens do seu currículo e treine explicá-los em voz alta.

## Conexões

- [[Avaliador de IA]]: a função vista pelo lado das tarefas do dia a dia.
- [[Alignerr]]: passo a passo de cadastro na plataforma.
- [[engenharia de prompt]]: entender prompts ajuda a avaliar respostas.
- [[Inteligência Artificial]]: visão geral da área.
