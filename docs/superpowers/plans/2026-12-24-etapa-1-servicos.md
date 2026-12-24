# Etapa 1: topo e etapas em Apps sob medida — plano

> **Para agentes:** use superpowers:executing-plans para seguir este plano tarefa por tarefa.

**Objetivo:** a página Apps sob medida mostra a oferta e o botão de orçamento sem rolar a tela.

**Arquitetura:** CSS novo no fim de `quartz/styles/custom.scss`, uma fonte em `quartz/static/fonts/`
e mudança de Markdown em uma nota. Nada no código do Quartz.

**Desenho:** `docs/superpowers/specs/2026-12-24-visual-por-tipo-de-pagina-design.md`, seções 1 a 3.

## Regras gerais

- Tijolo `#b0432f` no claro e `#e08a72` no escuro. Botão: `var(--light)` sobre `var(--secondary)`.
- Fonte Source Serif 4 itálico 500, só no itálico do topo e nos números.
- Um botão por página: o link **em negrito** dentro do topo.
- Sem HTML na nota. O marca-texto fica para a etapa 2 e o fundo dos cartões (`#fffdf9` e `#262019`)
  para a etapa 3, que é quem usa.
- Nada de push: publicar depende do sim do autor.

## O que pode dar errado

| Situação                                         | O esperado                                            | Tarefa |
| ------------------------------------------------ | ----------------------------------------------------- | ------ |
| Telas do app mais altas que o texto do topo      | o conteúdo seguinte começa depois delas, sem sobrepor | 1      |
| Lista numerada dentro de callout na mesma página | continua uma lista comum                              | 1      |
| Celular de 390 px                                | sem rolagem lateral da página; telas lado a lado      | 2      |
| Sair da página pelo menu, sem recarregar         | a outra página mostra data, tags e coluna direita     | 2      |
| Página comum com itálico, lista e callout        | nenhuma mudança                                       | 2      |

## Tarefa 1: estilos

**Arquivos:** `quartz/static/fonts/source-serif-4-italic-500.woff2` (e a licença OFL ao lado),
`quartz/styles/custom.scss`.

**Entrega para a tarefa 2:** callout `[!topo]` e classe `entrada`.

- [x] Declarar a fonte com `@font-face` e a variável `--tijolo` nos dois modos.
- [x] `.callout[data-callout="topo"]`: sem caixa, ícone e borda; título com a fonte dos títulos;
      `strong > a` como botão; com telas dentro, duas colunas a partir de 801 px.
- [x] `body:has(article.entrada)`: esconder data, tags, caminho de navegação e coluna direita; título
      da nota pequeno, em tijolo.
- [x] `article.entrada .el-ol > ol`: etapas numeradas. Listas em callout não têm `.el-ol`.
- [x] Item ativo do menu: azul no claro, `#d4a373` no escuro, com barra à esquerda nos dois.
- [x] Commit local, sem push.

## Tarefa 2: a página

**Arquivo:** `content/servicos/apps-sob-medida.md`.

- [x] `cssclasses: entrada` no frontmatter.
- [x] Callout `abstract` vira `topo`, com o mesmo texto e o mesmo link de orçamento, mais o link da
      lista de espera que já existe na página.
- [x] Catálogo e pedido no topo; configurações em "Um exemplo real", dentro de "As três fases". O aviso "Telas ilustrativas…"
      continua logo abaixo do topo.
- [x] O diagrama de "Como trabalho" vira quatro etapas, com as palavras do diagrama.
- [x] Conferir no preview, claro e escuro, em 1360×850 e 390×844:
  - fim do botão acima do fim da tela;
  - `href` do botão igual ao link de orçamento de "Peça um orçamento";
  - `scrollWidth` da página igual a `innerWidth`;
  - uma aula e uma nota comuns com data, tags e coluna direita, também chegando pelo menu.
- [x] Commit local, sem push.
