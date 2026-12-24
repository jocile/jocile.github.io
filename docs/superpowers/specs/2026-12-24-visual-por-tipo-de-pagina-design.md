# Visual por tipo de página

**Situação:** aprovado em 2026-12-24. Etapas 1 a 4 aplicadas.

## Como fica, em um exemplo

Você escreve isto na nota, sem HTML:

```markdown
---
title: Apps sob medida para pequenos negócios
cssclasses:
  - entrada
---

> [!topo] Tire o seu negócio _do caderno e do WhatsApp_
> Encomendas, clientes, sinal e entregas num lugar só.
>
> **[Solicite um orçamento](mailto:contato@jocile.com)** [Entre na lista de espera](mailto:contato@jocile.com)
```

E o site mostra isto:

```text
APPS SOB MEDIDA PARA PEQUENOS NEGÓCIOS        <- título da nota, pequeno, em tijolo
Tire o seu negócio                 ┌─────┐ ┌─────┐
do caderno e do WhatsApp           │ app │ │ app │
Encomendas, clientes, sinal...     │     │ │     │
[ Solicite um orçamento ]  Entre na lista  └─────┘ └─────┘
```

No Obsidian, `[!topo]` aparece como um callout comum. A nota continua legível nos dois lugares.

## Por que mudar

Hoje todas as páginas têm a mesma aparência, mas cada visitante chega com uma pergunta diferente.

| Página           | O visitante quer        | Ideia usada                        | Referência  |
| ---------------- | ----------------------- | ---------------------------------- | ----------- |
| Serviços, Início | decidir se é para ele   | título forte e um botão            | Open Design |
| Turma            | saber por onde seguir   | aulas em blocos numerados          | Aura        |
| Aula, nota       | entender e achar rápido | marca-texto amarelo no termo-chave | Basecamp    |

**Objetivos**

1. Quem chega em Serviços vê o que é oferecido e o botão de orçamento sem rolar a tela.
2. O aluno acha a aula que procura sem ler datas em inglês nem títulos sem acento.
3. Na aula, o termo importante salta aos olhos.

**Fora do escopo:** hospedagem, área restrita para alunos, página inicial nova do zero, mudança de
paleta e reescrita do conteúdo das aulas.

**Seria um fracasso, mesmo funcionando, se:**

- escrever uma nota passasse a exigir HTML;
- um upgrade do Quartz quebrasse o visual;
- a lista de aulas passasse a ser mantida à mão.

## Abordagens

| Abordagem                                 | A favor                                      | Contra                                                          |
| ----------------------------------------- | -------------------------------------------- | --------------------------------------------------------------- |
| **A. Classe na nota + CSS** (recomendada) | só Markdown; sobrevive a upgrade; reversível | layout limitado ao que o Markdown gera                          |
| B. Plugin próprio do Quartz               | liberdade total de HTML                      | código para manter a cada versão do Quartz                      |
| C. HTML pronto (Aura) dentro das notas    | visual pronto                                | quebra a edição no Obsidian; licença; Tailwind não é usado aqui |

A abordagem A usa o que o site já faz: `cssclasses` (como `cards`) e callouts próprios (como `nota`).

## O desenho

Tudo fica em `quartz.config.yaml`, `quartz/styles/custom.scss`, um arquivo de fonte e nas notas.
Nenhum arquivo de código do Quartz muda.

### 1. Base compartilhada

| Item                               | Claro                                     | Escuro                     | Contraste medido |
| ---------------------------------- | ----------------------------------------- | -------------------------- | ---------------- |
| Marca-texto (`textHighlight`)      | `#ffdf7e` (hoje `#d4d4d4`)                | `#5f4a17` (hoje `#34495a`) | 11,0 e 6,1       |
| Tijolo (números e título pequeno)  | `#b0432f`                                 | `#e08a72`                  | 5,3 e 6,8        |
| Botão (texto sobre o azul do site) | `#f9f6f0` em `#2f5d7c`                    | `#1c1715` em `#8fb3cc`     | 6,5 e 8,0        |
| Fundo dos cartões                  | `#fffdf9`                                 | `#262019`                  | —                |
| Item ativo do menu lateral         | azul do site (hoje `#d4a373`, só **2,1**) | mantém `#d4a373`           | 6,5 e 7,9        |

O mínimo recomendado para texto comum é 4,5. O item ativo do menu é um defeito atual, corrigido de
passagem. Como as pastas do menu já são azuis, ele ganha também uma barra à esquerda, para não
depender só da cor.

**Fonte:** só um arquivo novo, Source Serif 4 itálico 500 (cerca de 21 KB, licença OFL), em
`quartz/static/fonts/`, declarado com `@font-face` no `custom.scss`. Usada apenas no trecho em
itálico do topo e nos números.

### 2. Topo: o callout `[!topo]`

- Sem caixa, sem ícone e sem borda. O texto usa a cor normal, não o azul padrão dos callouts.
- O itálico do título usa a fonte serifada.
- O link **em negrito** vira o botão. Há no máximo **um** por página; os demais ficam como links.
- Imagens dentro do topo ficam à direita no computador. No celular, usam a rolagem lateral que o
  site já tem para telas lado a lado.
- O título da nota continua sendo o `h1` da página (bom para busca e leitor de tela). Ele só fica
  pequeno, acima do topo.

### 3. Classe `entrada`: Serviços e Início

- Esconde data, tempo de leitura, tags, caminho de navegação, sumário, backlinks e a lista automática da
  pasta. **O gráfico e o botão do mapa ficam**, a pedido do Jocile: a primeira versão os escondia.
- Lista numerada solta no texto vira etapas `01`, `02`, `03`, `04`. Listas dentro de callouts não mudam.

Em `servicos/apps-sob-medida.md`:

| Hoje                                             | Passa a ser                                                                         |
| ------------------------------------------------ | ----------------------------------------------------------------------------------- |
| callout `abstract` com o convite                 | `[!topo]` com o mesmo texto e o mesmo link de orçamento                             |
| três telas abaixo do convite                     | catálogo e pedido no topo; configurações em "Um exemplo real"                       |
| aviso "Telas ilustrativas, com dados fictícios…" | **continua logo abaixo do topo**, porque o catálogo e o Pix ainda não estão prontos |
| diagrama Mermaid de "Como trabalho"              | quatro etapas: Conversa, Regras escritas, Desenvolvimento, Piloto (com ajustes)     |

### 4. Classe `trilha`: página da turma

```text
LÓGICA DE PROGRAMAÇÃO
Do primeiro programa ao mini-banco
15 aulas · 60 horas · 26/11 a 18/12/2026
[ Começar pela aula 1 ]

┌ 01  Primeiros programas ────────────────────────┐
│ 1   Introdução à lógica e aos algoritmos  26/11 │
│ 2   Variáveis, constantes e primeiros...  27/11 │
├ 02  Repetir e organizar ────────────────────────┤
│ 5   Estruturas de repetição               02/12 │
└─────────────────────────────────────────────────┘
```

- Título da nota pequeno, sem data nem tags, como na `entrada`. O caminho de navegação continua.
- As aulas ficam num **cartão único**, com uma faixa por bloco e o total de aulas ao lado do nome.
- Blocos propostos para Lógica:

| Bloco                     | Aulas   |
| ------------------------- | ------- |
| 01 Primeiros programas    | 1 a 4   |
| 02 Repetir e organizar    | 5 a 7   |
| 03 Funções e o mini-banco | 8 a 12  |
| 04 Testar e entregar      | 13 a 15 |

- Uma **base do Obsidian** substitui a tabela do Dataview. É uma consulta só, agrupada por bloco. O
  bloco sai do número da aula, então **nenhuma aula precisa de campo novo**:

````markdown
```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - uc == 1
    - draft != true
formulas:
  Bloco: if(aula <= 4, "01 Primeiros programas", if(aula <= 7, "02 Repetir e organizar", if(aula <= 12, "03 Funções e o mini-banco", "04 Testar e entregar")))
  Tema: link(file, title.replace(/^uc[\d.]+ - /, ""))
  Data: note.date.format("DD/MM")
properties:
  note.aula:
    displayName: Aula
views:
  - type: table
    name: Aulas
    groupBy:
      property: formula.Bloco
      direction: ASC
    order:
      - aula
      - formula.Tema
      - formula.Data
    sort:
      - property: aula
        direction: ASC
    columnSize:
      formula.Tema: 480
```
````

- O número faz parte do nome do bloco porque a base ordena os grupos pelo texto.
- O `columnSize` evita títulos cortados no Obsidian. No site ele viraria uma largura mínima fixa e
  estouraria a tela do celular, então o CSS da `trilha` o anula.
- O botão "Abrir mapa da nota" fica discreto, na linha do título. O principal é "Começar pela aula 1".
- O CSS esconde o aviso em inglês "Showing 15 of 15 entries" e o nome da propriedade ("Bloco").
- A lista automática do fim da página ("15 items neste arquivo") some. Hoje ela repete as 15 aulas
  logo abaixo da tabela.
- O painel de propriedades some (`quartz-properties: false`), e carga horária e período vão para a
  frase do topo. As propriedades ficam na nota, porque a tabela de `turmas/index` as usa.
- Habilidades e Conhecimentos continuam abaixo dos blocos, sem mudança.

**Base ou Dataview?** Recomendo a base para as páginas de turma.

| Critério              | Dataview Serializer (hoje)            | Base                                               |
| --------------------- | ------------------------------------- | -------------------------------------------------- |
| Quem atualiza a lista | o Obsidian aberto, que regrava a nota | o Quartz, a cada publicação                        |
| Aula adiada ou nova   | a tabela fica velha até regravar      | aparece certa na publicação seguinte               |
| Agrupar por bloco     | quatro consultas                      | uma consulta                                       |
| Plugins no Obsidian   | dois da comunidade                    | nenhum, é recurso do próprio Obsidian              |
| Grafo e backlinks     | a turma aponta para as 15 aulas       | **perde os 15 links**; a turma some dos backlinks  |
| Busca do site         | acha a turma pelos títulos das aulas  | **não acha**; as próprias aulas continuam na busca |
| Ler a nota no GitHub  | tabela legível                        | aparece só o código da consulta                    |

A perda é pequena aqui: a aula já mostra a turma no caminho de navegação, e o menu lateral lista
todas as aulas.

**Outras páginas que usam Dataview** (fora destas etapas, uma por vez, se você quiser):

| Página                                                     | Cabe numa base?                                                                                                             |
| ---------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `turmas/programador de sistema/index.md`                   | sim, igual à de Lógica                                                                                                      |
| `teologia/Teologia -.md` (rascunho)                        | sim                                                                                                                         |
| `index.md`, "Novidades"                                    | talvez: a data viria do git no site e do arquivo no Obsidian; testar antes                                                  |
| `Top 10 topicos.md`                                        | não: testado, a base agrupa pela combinação de tags (`python, web` vira um grupo próprio) e não ordena grupos pela contagem |
| `notas/Inteligencia Artificial/Inteligência Artificial.md` | sim: **já trocada em 2026-12-24**, porque a consulta antiga deixava a tabela vazia                                          |

### 5. Aulas e notas

- `==termo==` marca **um termo ou expressão curta**, no máximo um ou dois por seção.
- **Sem link dentro da marca:** no modo escuro, o azul do link sobre ela tem contraste 3,8, abaixo de 4,5.
- Nove notas publicadas já usam a marca em trechos de 7 a 34 palavras. Com o amarelo, elas ficariam
  pesadas, então a marca passa a cobrir só o termo. O texto não muda.

| Nota                                                                          | Palavras marcadas |
| ----------------------------------------------------------------------------- | ----------------- |
| `notas/Inteligencia Artificial/mvp.md`                                        | 34                |
| `notas/Web designer/navbar com bootstrap.md`                                  | 28                |
| `notas/Inteligencia Artificial/Ferramentas de IA/Perplexity.md`               | 25                |
| `turmas/programador de sistema/…/uc2.15 - Analise de dados com transacoes.md` | 21                |
| `notas/Metodologias-Didaticas/Método Cornell.md`                              | 18                |
| `notas/Obsidian/Sistema Johnny.Decimal.md`                                    | 15                |
| `notas/Obsidian/Zettelkasten.md`                                              | 14                |
| `notas/Obsidian/Metodologias de organizacao.md`                               | 10                |
| `notas/Inteligencia Artificial/Ferramentas de IA/OpenClaw.md`                 | 7                 |

## Etapas

Uma etapa por vez, cada uma útil sozinha e publicada só com o seu sim.

| Etapa | O que entra                                                    | Pronto quando                                                                                                     |
| ----- | -------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 1     | Base (menos o marca-texto), topo, `entrada` em apps sob medida | botão visível sem rolar em 1360×850 e 390×844; link de orçamento abre o e-mail com o modelo                       |
| 2     | Marca-texto e as nove notas                                    | nenhuma marca com mais de 6 palavras fora de código                                                               |
| 3     | `trilha` na turma de Lógica                                    | as 15 aulas aparecem uma vez cada, na ordem, com acento e data `dd/MM`, geradas pela base; `CLAUDE.md` atualizado |
| 4     | `entrada` em Agentes de IA, índice de Serviços e Início        | desenho da Início aprovado antes, porque ela **ainda não foi testada**                                            |

**Conferência em todas as etapas:** build sem erro, modos claro e escuro, 1360 px e 390 px sem
rolagem lateral, e uma aula e uma nota comuns sem mudança indesejada.

**Voltar atrás:** cada etapa é um commit, então `git revert` desfaz uma sem afetar as outras.

**Como saber se ajudou:** contar os e-mails com o assunto "Orçamento de app sob medida", que o botão
já preenche. Se as visitas forem poucas, isso dá um sinal, não uma prova.

## O que já foi testado e o que não foi

| Ponto                                                                            | Situação                                                              |
| -------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| O Quartz aceita `[!topo]`, `cssclasses` e tabela com os comentários do Dataview  | testado num site temporário, fora do repositório                      |
| Topo e etapas, claro no computador, escuro no computador e no celular            | testado no navegador, sobre o site real                               |
| Cartão único da trilha, claro no computador e escuro no celular                  | testado no navegador, sobre o site real                               |
| Base agrupada com as 15 aulas reais: 15 de 15, na ordem, com acento e data curta | testado num site temporário, fora do repositório                      |
| A mesma base aberta no Obsidian 1.16.2                                           | testado em 2026-12-24: 15 aulas, quatro blocos, acento e data `dd/MM` |
| Rolagem lateral das telas do app dentro do topo, no celular                      | **não testada**: no teste, as telas ficaram empilhadas                |
| Página Início                                                                    | testada em 2026-12-24, claro e escuro, em 1360, 1000 e 390 px         |

## Riscos

| Risco                                                                        | O que fazer                                                                                                |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| A fórmula se comportar diferente no Obsidian                                 | o site continua certo, porque quem monta a página é o Quartz; ajustar a fórmula                            |
| Uma versão nova mudar o HTML da base                                         | o cartão perde o visual, mas a tabela continua legível; conferir a cada upgrade                            |
| A marca-texto virar enfeite e perder o efeito                                | a regra de um ou dois por seção                                                                            |
| Uma turma mudar de datas e os blocos ficarem errados                         | os blocos dependem do número da aula, não da data                                                          |
| A prévia de um link copiar o artigo e aplicar o visual dele à página de trás | as regras no `body` exigem `.center article.<classe>`; corrigido na etapa 3, valia também para a `entrada` |

## Decisões minhas, para você conferir

1. A trilha é um cartão único, e não quatro cartões em duas colunas como no primeiro teste. É o que a
   base gera sem HTML na nota.
2. O diagrama de "Como trabalho" vira quatro etapas numeradas.
3. A Início não tem botão: ela atende três públicos, e os cartões "Por onde começar" já encaminham. Usa `entrada` mais a classe `retrato`, que só cuida da foto redonda e também serve aos currículos (`curriculo` e `curriculo-en`) e aos currículos dos agentes (`servicos/agente-*`), e o topo reaproveita o texto que já existia.
4. Os tons de fundo por área (turmas azulado, serviços pêssego, teologia lilás) ficaram de fora. São
   mais seis cores para manter e nenhum dos três objetivos depende deles.
5. Neste desenho, só a página de Lógica troca o Dataview pela base.
6. Os nomes dos quatro blocos e a frase "Do primeiro programa ao mini-banco" são sugestões.

## O que fica com quem constrói

Espaçamentos, tamanhos intermediários de título e o ponto de quebra entre celular e computador,
desde que os critérios das etapas sejam cumpridos.

## Referências e licenças

| Referência  | O que foi aproveitado                 | Cuidado                                                                |
| ----------- | ------------------------------------- | ---------------------------------------------------------------------- |
| Basecamp    | marca-texto e um botão por página     | não copiar marca nem republicar o `DESIGN.md` do getdesign.md          |
| Open Design | título com itálico e etapas numeradas | não foi achada licença na coleção da Asimov; só as ideias foram usadas |
| Aura        | turma como caminho de aulas           | plano grátis é "Personal use only"; nenhum código ou modelo copiado    |
