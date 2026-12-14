# Plano de melhorias de design do jocile.com

Passo a passo para aplicar as melhorias sugeridas em 2026-12-12, depois de analisar o site no
ar (desktop e celular). Este arquivo fica fora de `content/` e não é publicado.

Princípio: fundos quentes (creme no claro, marrom no escuro) com azul como cor de destaque, e
mexer só em `quartz.config.yaml` (`configuration.theme.colors`), em
`quartz/styles/custom.scss` (fora da camada `quartz-base`, então vence o CSS do Quartz) e no
conteúdo. Nada no código do Quartz, para sobreviver aos upgrades.

> **Mudança de rumo (2026-12-14):** o plano original usava o vinho (`#8b263e`) como cor de
> destaque. Ao aplicar, a cor passou a ser azul nos dois modos: azul-petróleo `#2f5d7c` no
> claro (6,5:1 sobre o creme) e azul-aço `#8fb3cc` no escuro (8,0:1 sobre `#1c1715`). Os
> passos abaixo já mostram os valores em azul.

| Passo | O que resolve | Onde | Esforço | Situação |
| --- | --- | --- | --- | --- |
| 0 | Preparar branch e preview | git | 2 min | feito |
| 1 | Contraste das datas e cor de destaque | config | 5 min | feito |
| 2 | Modo escuro com a identidade do site | config | 10 min | feito |
| 3 | Links sem "pílula" no texto | custom.scss | 10 min | feito |
| 4 | Callouts nas cores da paleta | custom.scss | 15 min | feito |
| 5 | Cards de "Atualizações" | conteúdo e custom.scss | 20 min | feito |
| 6 | Hierarquia da página inicial | conteúdo e custom.scss | 20 min | feito |
| 7 | Conferir e publicar | git | 10 min | pendente |

Os passos 0 a 4 estão no branch `design` (commit de 2026-12-14), conferidos no preview nos
dois modos. Falta conferir a largura de celular, o que fica para o passo 7.

Faça um passo por vez e confira no preview antes de seguir: assim fica claro qual mudança
causou cada efeito.

## Passo 0: preparar

```powershell
git switch v5
git pull
git switch -c design
npx quartz build --serve
```

Abra `http://localhost:8080`. Páginas para conferir a cada passo:

- `/` (página inicial);
- `/turmas/logica-de-programacao/uc1.11---registros-com-dicionarios-criando-contas`
  (aula com callouts, código e links);
- o botão de sol/lua, para ver os dois modos;
- o celular: no navegador, ferramentas de desenvolvedor (F12) e modo dispositivo, 375 px.

## Passo 1: contraste (modo claro)

Hoje as datas (`gray`) têm 3,5:1 sobre o creme e o hover (`tertiary`) tem 2,1:1. O mínimo
para texto pequeno (WCAG AA) é 4,5:1.

Em `quartz.config.yaml`, `configuration.theme.colors.lightMode`:

```yaml
        gray: "#6f655d" # Subtítulos e datas (5,3:1 sobre o creme)
        secondary: "#2f5d7c" # Links e nós do gráfico: azul-petróleo (6,5:1)
        highlight: "rgba(47, 93, 124, 0.10)" # Fundo de destaques/tags
```

Um azul claro como o `#7b97aa` daria só 3:1 sobre o creme: no claro, o azul precisa ser escuro.

O `tertiary` (`#d4a373`) continua: ele também colore nós do gráfico e detalhes, onde funciona.
O problema é só usá-lo como cor de texto no hover, o que o passo 3 resolve.

**Conferir:** datas e "Leitura de N min" mais legíveis, sem perder o tom quente.

## Passo 2: modo escuro com a identidade do site

O escuro original era cinza neutro com links azul-aço `#7b97aa` (5,8:1, apagado ao lado do
texto). Proposta: fundo quente, mantendo o azul-aço, só que mais claro. Contrastes medidos
sobre `#1c1715`.

Em `configuration.theme.colors.darkMode`:

```yaml
      darkMode:
        light: "#1c1715" # Fundo: marrom quase preto
        lightgray: "#3a312d" # Bordas e divisores
        gray: "#9c9189" # Datas (5,8:1)
        darkgray: "#e3dad2" # Texto principal (12,9:1)
        dark: "#f4eee8" # Títulos
        secondary: "#8fb3cc" # Links: azul-aço clareado (8,0:1)
        tertiary: "#d4a373" # Detalhes, o mesmo do claro (7,9:1)
        highlight: "rgba(143, 179, 204, 0.12)" # Fundo de destaques/tags
        textHighlight: "#34495a"
```

**Conferir:** trocar de modo e reconhecer o mesmo site; blocos de código continuam legíveis
(o tema de sintaxe do código é separado e não muda).

## Passo 3: links sem "pílula" no texto

O Quartz dá fundo bege a todo link interno (`a.internal` em `quartz/styles/base.scss`). Em
listas de links, como a página inicial, isso vira uma colcha de retalhos. A proposta é um
sublinhado fino na cor de destaque (`--secondary`) dentro do texto das páginas, com o fundo aparecendo só no hover.

Acrescente ao fim de `quartz/styles/custom.scss`:

```scss
/* =========== Links no texto: sublinhado em vez de fundo =========== */
article a.internal:not(.tag-link),
article a.external {
  background-color: transparent;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 0.2em;
  text-decoration-color: color-mix(in srgb, var(--secondary) 40%, transparent);
  transition: text-decoration-color 0.2s ease, background-color 0.2s ease;

  &:hover {
    color: var(--secondary); /* não troca para o tertiary, que tem pouco contraste */
    text-decoration-color: var(--secondary);
    background-color: var(--highlight);
  }
}
```

Por que `article` e `:not(.tag-link)`: restringe a mudança ao texto das notas. Explorador,
breadcrumb, tags e índice continuam como estão.

**Conferir:** a lista da página inicial fica mais leve; links continuam claramente clicáveis;
tags (`#python/dicionarios`) mantêm o fundo.

## Passo 4: callouts nas cores da paleta

Os callouts usam as cores padrão do Quartz (azuis e verde-água), que destoam do creme. Cada
tipo define três variáveis: `--color` (título e ícone), `--border` e `--bg`. Basta redefini-las.
Os tons abaixo têm pelo menos 5:1 de contraste nos dois modos.

Acrescente ao fim de `quartz/styles/custom.scss`:

```scss
/* =========== Callouts na paleta do site =========== */
.callout {
  &[data-callout="info"],
  &[data-callout="abstract"],
  &[data-callout="note"],
  &[data-callout="todo"] {
    --color: #2f5d7c; /* azul-petróleo */
    --border: #2f5d7c44;
    --bg: #2f5d7c0d;
  }
  &[data-callout="tip"],
  &[data-callout="success"] {
    --color: #5e6b2e; /* verde-oliva */
    --border: #5e6b2e44;
    --bg: #5e6b2e10;
  }
  &[data-callout="warning"],
  &[data-callout="question"] {
    --color: #9a5b13; /* âmbar */
    --border: #9a5b1344;
    --bg: #9a5b1310;
  }
}

:root[saved-theme="dark"] .callout {
  &[data-callout="info"],
  &[data-callout="abstract"],
  &[data-callout="note"],
  &[data-callout="todo"] {
    --color: #8fb3cc;
    --border: #8fb3cc44;
    --bg: #8fb3cc12;
  }
  &[data-callout="tip"],
  &[data-callout="success"] {
    --color: #a7b56a;
    --border: #a7b56a44;
    --bg: #a7b56a12;
  }
  &[data-callout="warning"],
  &[data-callout="question"] {
    --color: #c9a24a;
    --border: #c9a24a44;
    --bg: #c9a24a12;
  }
}
```

`danger`, `failure`, `bug`, `example` e `quote` ficam com as cores do Quartz: vermelho para
erro é uma convenção que ajuda os alunos.

O `todo` entrou depois: "Em grupos de 3", na uc1.11, é um callout `todo`, e no Quartz ele
divide a regra com `info`. Sem ele, o bloco ficava azul-ciano.

Depois entrou também o `nota` (10 callouts `[!nota]`, em português, que o Quartz não conhece e
pintava com o azul padrão `#448aff`). Os apelidos oficiais (`summary`, `check`, `done`,
`important`, `cite` etc.) não precisam: o Quartz já os converte no tipo principal.

**Conferir na aula uc1.11:** "Resumo da aula", "Em grupos de 3" e "Registro" em azul; dicas em
verde-oliva; os tipos continuam distinguíveis entre si, nos dois modos.

## Passo 5: cards de "Atualizações"

A seção vem de uma consulta Dataview serializada em `content/index.md`. Três ajustes:

1. **Horário errado.** A consulta usa `hh` (relógio de 12 horas, sem AM/PM): `04:11` pode ser
   16:11. Troque por `HH`. Aproveite para um formato mais natural:

   ```text
   dateformat(file.mtime, "dd LLL, HH:mm") as "Data",
   ```

   Edite a consulta dentro do comentário `QueryToSerialize` **no Obsidian** e deixe o plugin
   regenerar a tabela. Editar a tabela à mão é perdido na próxima serialização.

2. **Nome de arquivo como título.** `cursos_senac_sobral` e `cursos_senac_sobral_psg` aparecem
   com o nome do arquivo porque não têm `title` no frontmatter. Acrescente, por exemplo:

   ```yaml
   title: Cursos presenciais no Senac Sobral
   ```

   e `title: Cursos gratuitos PSG no Senac Sobral`. O mesmo problema existe em outras notas
   sem `title`; a skill `obsidian-quartz-formatter` faz isso em lote.

3. **Descrição vazia.** `cursos_senac_sobral_psg` mostra `-` no card. Um `description` no
   frontmatter resolve.

4. **Variáveis do Obsidian (feito).** O CSS de cards em `custom.scss` veio do Obsidian e usa
   `--cards-padding`, `--cards-background`, `--background-modifier-border`, `--text-muted` e
   outras que não existem no Quartz: os cards saíam sem borda, fundo nem espaçamento. Agora um
   bloco `.cards, .list-cards { ... }` as define com as variáveis do Quartz (`--light`,
   `--lightgray`, `--gray`), que já acompanham o modo. Detalhes:

   - o bloco fica **antes** das classes `.cards-cols-N`: elas têm a mesma especificidade e
     redefinem `--cards-columns`, então precisam vir depois para vencer;
   - o padrão `--cards-columns` é de 2 colunas, usado no celular (abaixo de 400pt);
   - os títulos dos cards ficam sem o sublinhado do passo 3 (`.cards td a.internal`).

   Conferido nos dois modos e a 375 px. No preview, depois de mudar o `custom.scss`, recarregue
   sem cache (Ctrl+Shift+R): o navegador pode manter o `index.css` antigo.

5. **Título do card (feito).** O `title` no frontmatter não chega aos cards: `file.link`
   serializa `[[arquivo]]` sem apelido, e o Quartz mostra o texto do link como está. A
   primeira coluna da consulta passou a ser:

   ```text
   link(file.path, default(title, file.name)) AS "✨ Atualizações",
   ```

   que serializa `[[arquivo\|Título]]` (o `\|` escapa a barra dentro da tabela; o Quartz lê
   bem). O horário ficou em `"dd.MMMM - HH:mm"`.

**Conferir:** cards com borda, títulos legíveis, horário de 24 h e nenhum `-` solto.

## Passo 6: hierarquia da página inicial

Hoje, depois da apresentação, vêm 10 links com o mesmo peso. Proposta para `content/index.md`:

```markdown
## Para alunos

- 👨‍💻 [[turmas/logica-de-programacao/index|Turma atual: Lógica de programação]]
- 🎓 Cursos presenciais no Senac em Sobral e gratuitos PSG
- 📚 Blog de aulas passadas

## Sobre mim

- 🎓 Minha formação
- 📁 Projetos, com exercícios e materiais de aulas
- 📝 Notas sobre tecnologia
- 💼 Oportunidades de trabalho
```

(Use os links que já existem hoje; o exemplo mostra só o agrupamento.)

O botão "Turma atual" usa `var(--text-accent)`, que é uma variável do Obsidian. Para ficar
igual nos dois modos do site, troque por `var(--secondary)` e `var(--light)`:

```html
<a class="internal-link" href="/turmas/logica-de-programacao/"><button style="font-size: 14px; padding: 12px 20px; border-radius: 8px; border: none; cursor: pointer; background: var(--secondary); font-weight: 600; color: var(--light);">👨‍💻 Lógica de programação</button></a>
```

**Conferir:** um aluno chegando pelo celular acha a turma atual sem rolar a página.

**Feito (2026-12-14).** O botão abre a seção "Para alunos" com o texto "Turma atual: Lógica de
programação". "Próximas turmas" virou item dessa lista, e Teologia e Tópicos foram para "Sobre
mim". Na primeira conferência a 375 px, o botão ficou cortado no pé da tela: o avatar
flutuando à esquerda espremia o callout numa coluna estreita e alta. Uma regra
`@media (max-width: 600px)` em `custom.scss` centraliza o avatar (110 px) acima do callout.
Com isso, o botão aparece na primeira tela.

## Passo 7: conferir e publicar

```powershell
$env:CI = "1"; npx quartz build
```

- Build sem falhas, com só o aviso conhecido do `footer`.
- Percorrer as páginas do passo 0 nos dois modos e no celular.
- Abrir 2 ou 3 aulas mais antigas: elas usam callouts e tabelas que a uc1.11 não tem.

Depois (os passos 0 a 4 já têm commit no `design`; aqui entram os passos 5 e 6):

```powershell
git add quartz/styles/custom.scss content/index.md content/cursos_senac_sobral*.md
git commit -m "Design: cards de Atualizações e hierarquia da página inicial"
git switch v5
git merge design
git push origin v5
```

O push publica o site. Depois dele, confira o deploy filtrando pelo workflow certo:

```powershell
gh run list -R jocile/jocile.github.io --workflow deploy.yml --limit 1
```

## O que não mudar

- O tema `@quartz-themes/core` fica com `enabled: false` (testado: troca a paleta inteira).
- Não editar arquivos em `quartz/styles/` além do `custom.scss`: eles são sobrescritos no
  próximo upgrade do Quartz.
