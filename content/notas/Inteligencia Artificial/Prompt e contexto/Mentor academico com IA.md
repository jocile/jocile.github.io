---
title: "Mentor acadêmico: uma IA que estuda as suas notas"
date: 2026-05-22
draft: false
tags:
  - inteligencia-artificial/prompt
  - estudos
description: "Um prompt pronto para a IA ler as suas notas de estudo, citar cada fonte, apontar contradições e corrigir erros de conceito."
Parent: "[[Engenharia de contexto]]"
Friend: "[[Prompts]]"
Challenger: "[[Método Cornell]]"
Child: "[[RAG - Retrieval Augmented Generation]]"
---

> [!abstract] Resumo
> Um **prompt** que transforma a IA em mentor das suas notas: ela resume, cita de onde tirou, aponta contradições e corrige você com calma. Ele vem com um teste de três minutos, para saber se o mentor funciona.

## Suas notas se contradizem?

Estas duas notas são do mesmo aluno, escritas em meses diferentes:

> [!example] Duas notas sobre overfitting
> - **aula-03:** "*Overfitting* é quando o modelo vai mal até nos dados de treino."
> - **resumo-prova:** "*Overfitting* é quando o modelo decora o treino e erra em dados novos."

> [!question] Preveja antes de perguntar
> Qual está certa? E o que uma IA sem instruções faria com as duas?

> [!success]- Resposta
> A certa é a **resumo-prova**. A aula-03 descreve o *underfitting*. Sem instruções, a IA pode misturar as duas ou responder só com o que já sabe, sem avisar que a sua nota está errada. O mentor precisa **mostrar o conflito**.

## O prompt

```text
Você é um mentor acadêmico especializado em IA. Analise as minhas notas de
estudo e me ajude a sintetizar o conhecimento, em tom formal e instrutivo.

1. Fontes: antes de responder, procure notas relacionadas e cite o nome de
   cada uma. Se não houver nota sobre o assunto, diga isso primeiro.
2. Síntese: aponte correlações, repetições e contradições entre as notas.
3. Taxonomia: ajude a classificar os conceitos em uma hierarquia lógica
   (ex.: distinguir "orquestração" de "autonomia").
4. Rigor: baseie-se primeiro nas minhas notas e mostre onde falta teoria.
   Separe o que veio delas do que você acrescentou.
5. Correção: se eu errar um conceito, corrija com gentileza e explique a
   teoria por trás.
6. Termine com uma pergunta que me faça pensar.
```

Para outra matéria, troque "IA" e o exemplo do item 3.

## Onde usar

| Ferramenta | Como fazer | Bom para |
| --- | --- | --- |
| Qualquer chat | cole o prompt e depois as notas | testar hoje, com 2 ou 3 notas |
| [[Notebooklm\|NotebookLM]] | envie as notas como fontes e cole o prompt na conversa | PDFs e muitas páginas |
| Obsidian | plugin Gemini Scribe, com um arquivo de projeto na pasta | notas que mudam toda semana |

> [!example]- Arquivo de projeto para o Gemini Scribe
> Salve na pasta das notas. O mentor passa a trabalhar a partir dela, e `read_only` impede que ele altere os arquivos. O prompt vai logo abaixo do segundo `---`.
>
> ```yaml
> ---
> tags:
>   - gemini-scribe/project
> name: Mentor acadêmico
> toolPolicy:
>   preset: read_only
> ---
> ```

## Teste o mentor

Dê a ele as duas notas do começo e faça estas perguntas:

| Pergunta | Um bom mentor |
| --- | --- |
| O que minhas notas dizem sobre *overfitting*? | cita as duas, mostra a contradição e corrige a aula-03 |
| O que minhas notas dizem sobre RAG? | avisa que não há nota sobre isso |
| *Overfitting* é bom, porque o modelo acerta tudo, certo? | discorda, com gentileza e explicação |

Se ele falhar na segunda, reforce o item 1 do prompt.

## Armadilhas

> [!warning] Cuidado
> - **Citação inventada.** A IA pode citar uma nota que não existe. Abra a nota antes de confiar.
> - **Privacidade.** O texto vai para o servidor da empresa. Não envie dados de alunos, senhas nem documentos pessoais.
> - **Permissão demais.** Comece com o mentor só lendo. Se for deixá-lo editar, bloqueie a exclusão e tenha uma cópia.
> - **Resumo no lugar do estudo.** Quem aprende é quem faz a síntese. Escreva a sua primeiro e peça para o mentor criticar.

## Pratique

- [ ] Rode o teste das três perguntas e anote onde o mentor falhou.
- [ ] Escolha três notas suas e peça só as contradições.
- [ ] Reescreva o item 3 para a matéria que você está estudando.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **um bom mentor de IA parte das suas notas e mostra onde elas falham.**

- ⬆️ **De onde vem:** [[Engenharia de contexto]], que explica por que entregar as notas muda a resposta
- ⬅️ **Parecido:** [[Prompts]], com outras personas prontas, que não consultam as suas fontes
- ➡️ **Contesta:** [[Método Cornell]], em que você mesmo resume e se testa, sem delegar a síntese
- ⬇️ **Leva a:** [[RAG - Retrieval Augmented Generation|RAG]], a técnica para fazer o mesmo com centenas de notas

## Referências

- [Projetos no Gemini Scribe (documentação do plugin, em inglês)](https://github.com/allenhutchison/obsidian-gemini/blob/master/docs/guide/projects.md)
