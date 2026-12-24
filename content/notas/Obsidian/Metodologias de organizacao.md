---
title: Metodologias de organização
description: 'cria um sistema de produtividade completo: o Johnny.Decimal cuida da
  estrutura de pastas, o PARA da priorização e o Zettelkasten das notas de pensamento..'
date: '2026-08-18'
draft: false
tags:
- método
---

#Obsidian 


#organização

Integrar o [[Metodo PARA]], o [[Zettelkasten]] e o [[Sistema Johnny.Decimal.md|Sistema Johnny.Decimal]] no Obsidian cria um ==sistema de produtividade completo==: o Johnny.Decimal cuida da estrutura de pastas, o PARA da priorização e o Zettelkasten das notas de pensamento.

Aqui está o passo a passo para essa arquitetura:

## 1. A Estrutura de Pastas (Johnny.Decimal + PARA)

Em vez de usar apenas pastas soltas, use a numeração do Johnny.Decimal para organizar os pilares do PARA. No seu explorador de arquivos do Obsidian, ficaria assim:

- `10-19 PROJETOS` (O que você está fazendo agora, com início e fim)
 
 - `11.01 Lançamento do Site`
 - `12.05 Curso de Inglês`
 
- `20-29 ÁREAS` (Responsabilidades contínuas)
 
 - `21.01 Saúde e Treinos`
 - `22.02 Finanças Pessoais`
 
- `30-39 RECURSOS` (Onde vive o Zettelkasten)
 
 - `31.01 Notas de Leitura`
 - `32.01 Notas Permanentes (O "Cérebro")`
 
- `40-49 ARQUIVOS` (Concluídos)
 
 - `41.01 Projetos Antigos 2023`
 

## 2. O Fluxo do Zettelkasten (Dentro de Recursos)

Para que o Zettelkasten funcione no Obsidian, esqueça as pastas para as notas individuais. Use o poder dos Links Internos (`[[ ]]`):

- Notas de Literatura: Salve em `31.01`. Use um template para anotar a fonte (URL ou Livro).
- Notas Permanentes: Salve em `32.01`. Use MOCs (Map of Content).
 
 - _Dica:_ Crie uma nota chamada `[[MOC Psicologia]]`. Dentro dela, liste links para suas notas permanentes sobre o tema. Isso evita que suas notas fiquem "perdidas" na pasta.
 

## 3. Integração Prática (O "Pulo do Gato")

A grande vantagem de unir os três é a rastreabilidade:

1. Você está estudando para um Projeto (`11.01`).
2. Lê um artigo e cria uma Nota de Literatura (`31.01`).
3. Dessa leitura, extrai um insight para sua Nota Permanente (`32.01`).
4. No corpo da nota do seu Projeto, você apenas linka: `[[Insight sobre X]]`.

## Plugins Recomendados para turbinar isso:

- Templater: Para criar notas de projeto ou Zettelkasten já com a estrutura certa.
- Dataview: Para listar automaticamente todos os projetos ativos (`10-19`) em uma nota de resumo.
- Periodic Notes: Para criar notas diárias onde você captura as "Notas rápidas".

## Referências

Vídeo explicativo: [I Built a Second Brain That Organises Itself (and you can too!) - YouTube](https://www.youtube.com/watch?v=g8hmAjogElQ)
