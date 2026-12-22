---
title: Documentação com Markdown
date: '2026-08-09'
draft: false
tags:
  - documentacao
  - markdown
description: "Como escrever a documentação de um projeto em Markdown: um README pronto para adaptar, a sintaxe básica e os editores que ajudam."
---

> [!abstract] Resumo
> **Markdown** é uma forma de escrever texto formatado usando só caracteres comuns, como `#` e `*`. Nesta nota montamos o README de um projeto, vemos a sintaxe básica e conhecemos os editores que ajudam.

## Comece por um README

Quem abre o seu projeto no GitHub lê primeiro o arquivo `README.md`. Sem ele, a pessoa precisa adivinhar o que o código faz. Um exemplo para o **mini-banco**:

````markdown
# Mini-banco

Sistema bancário em Python para praticar funções e listas.

## Como rodar

1. Clone o repositório.
2. Execute no terminal:

```bash
python main.py
```

## O que já funciona

- [x] Depósito
- [x] Saque
- [ ] Extrato em PDF

| Operação | Limite  |
| -------- | ------- |
| Saque    | R$ 500  |
| Depósito | sem limite |

> Projeto de estudo. **Não use com dinheiro real.**
````

Copie para um arquivo `README.md`, abra a pré-visualização do seu editor e compare cada símbolo com o resultado.

> [!info] Definição
> **Markdown** é uma linguagem de marcação leve: um arquivo de texto simples, com extensão `.md`, que pode ser convertido em HTML e em outros formatos.

## Por que usar Markdown

- **Fácil**: a sintaxe básica se aprende em poucos minutos.
- **Rápido**: formatamos sem tirar a mão do teclado.
- **Limpo**: o arquivo continua legível mesmo sem conversão.
- **Flexível**: o mesmo texto vira página web, PDF ou apresentação, e abre em qualquer editor.

Para quem programa há mais uma vantagem: por ser texto simples, o Git mostra exatamente qual linha da documentação mudou.

## Sintaxe básica

| Formato | Como escrever | Resultado |
| --- | --- | --- |
| Itálico | `*texto*` | *texto* |
| Negrito | `**texto**` | **texto** |
| Riscado | `~~texto~~` | ~~texto~~ |
| Código na linha | `` `print()` `` | `print()` |
| Link | `[GitHub](https://github.com)` | [GitHub](https://github.com) |
| Imagem | `![legenda](foto.png)` | mostra a imagem |
| Imagem com link | `[![legenda](foto.png)](https://github.com)` | imagem clicável |
| Títulos | `#` até `######` | níveis de h1 a h6 |

Blocos que ocupam mais de uma linha:

```markdown
- item sem ordem
- outro item
  - item dentro do item (recuado)

1. primeiro passo
2. segundo passo

> Texto citado

Frase com nota de rodapé.[^1]

[^1]: Texto da nota.
```

### Escapar símbolos

Para mostrar o símbolo em vez de formatar, use a barra invertida: `\*assim\*` aparece como \*assim\*, com os asteriscos.

### Vídeo do YouTube no README

O GitHub não incorpora vídeos do YouTube. O jeito é usar a miniatura como imagem com link (troque `ID` pelo código do vídeo):

```markdown
[![Assista ao vídeo](https://img.youtube.com/vi/ID/0.jpg)](https://www.youtube.com/watch?v=ID)
```

## Ferramentas

| Editor | Onde roda | Quando escolher |
| --- | --- | --- |
| [[IDE VScode\|VS Code]] | Windows, Linux e Mac | documentação junto do código |
| [[Obsidian]] | Windows, Linux, Mac e celular | anotações ligadas entre si |
| [StackEdit](https://stackedit.io) | navegador | escrever sem instalar nada |
| [Dillinger](https://dillinger.io) | navegador | testar e exportar rápido |
| [Typora](https://typora.io) | Windows, Linux e Mac | ver o texto já formatado enquanto digita |

> [!warning] Conferir atualização
> A versão anterior desta nota indicava outros editores. O **Atom** foi [encerrado pelo GitHub em 2022](https://github.blog/news-insights/product-news/sunsetting-atom/). Não confirmamos se MacDown, MarkdownPad, Remarkable e Minimalist Markdown ainda recebem atualizações, por isso saíram da tabela. O Typora é pago; confira o preço no site.

## Armadilhas e contrapontos

> [!warning] Erros comuns
> - **Cada site tem o seu dialeto**: tabelas, notas de rodapé, listas de tarefas e texto riscado não fazem parte do Markdown original. Teste onde o texto vai ser publicado.
> - **`#Título` sem espaço** não vira título em muitos sites. Escreva `# Título`.
> - **Quebra de linha**: um Enter só costuma juntar as linhas. Deixe uma linha em branco para criar outro parágrafo.
> - **Tabela complexa**: não dá para mesclar células. Se precisar disso, use HTML ou uma planilha.
>
> **Quando não usar:** documentos com diagramação rígida, como um formulário ou um trabalho com margens exigidas, ficam melhores em um editor de texto como o Word.

## Pratique

- [ ] Crie o `README.md` de um projeto seu com título, descrição, como rodar e uma tabela.
- [ ] Acrescente uma lista de tarefas com o que falta fazer.
- [ ] Faça o [tutorial interativo de Markdown](https://www.markdowntutorial.com), que é gratuito e roda no navegador.

## Conexões

- [[markdown|Markdown]]: referência rápida com mais exemplos de sintaxe.
- [[Documentando-seu-codigo]]: o que documentar além do README.
- [[05-editor-de-Diagramas-mermaid|Editor de diagramas Mermaid]]: diagramas escritos como texto.
- [[Comandos git e GitHub]]: como enviar o README para o repositório.

## Referências

- [Sintaxe original do Markdown (Daring Fireball)](https://daringfireball.net/projects/markdown/syntax)
- [Início rápido para escrever no GitHub](https://docs.github.com/pt/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github)
- [Guia de Markdown no Gist](https://gist.github.com/AlexandreQuintela/168e6fa0b6fc5c740c8658c9a5086914)
- [Exemplos de Markdown](https://gist.github.com/ww9/44f08d44327a40d2ab309a349bebec57)
