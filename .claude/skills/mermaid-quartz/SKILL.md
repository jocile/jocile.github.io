---
name: mermaid-quartz
description: Use ao criar, corrigir ou revisar diagramas Mermaid em notas do Obsidian que serão publicadas no jocile.com (Quartz v5), como fluxograma, diagrama de sequência, de classes, ER, de estados, Gantt, mindmap, timeline, gitGraph, pizza, quadrante, Sankey, XY, block ou architecture. Também quando um diagrama aparece como "Parse error", fica ilegível no modo escuro, ignora o tema ou funciona no Obsidian e não no site, ou quando o usuário pede para "desenhar", "diagramar", "visualizar um processo" ou "fazer um fluxograma" numa aula ou nota.
---

# Diagramas Mermaid publicáveis no Quartz

Bloco de código cercado com a linguagem `mermaid` dentro da nota. O mesmo bloco aparece no Obsidian e no site, **desde que siga as regras da seção "Motor"**, que vieram de testes no build deste site.

Sintaxe completa de cada tipo: `references/<tipo>.md`. Recursos comuns (comentários, estilos, caracteres especiais, quebras de linha): `references/reference.md`.

## Motor: Pele, não mermaid.js

O Quartz deste site (`@quartz-community/obsidian-flavored-markdown`, opção `diagramRenderer: "pele"`) **e o Obsidian 1.15+** desenham os diagramas com o **Pele** ([pele.run](https://pele.run)), um renderizador leve que aceita a sintaxe do Mermaid 12.1. O Obsidian e o site usam o mesmo motor. Consequências, todas verificadas no preview local:

| Recurso                                                                      | No site                                                   | O que fazer                                                                       |
| ---------------------------------------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------------------------------------- |
| Os 16 tipos da tabela abaixo, além de `kanban`, `packet-beta` e `radar-beta` | Renderizam                                                | Pode usar                                                                         |
| `%%{init: {...}}%%`, `theme`, `themeVariables`                               | **Ignorados** (sem erro)                                  | Não use. As cores vêm do tema creme/azul do site e trocam sozinhas no modo escuro |
| Frontmatter `---\ntitle: X\n---` no início do diagrama                       | Mostra o título                                           | Pode usar                                                                         |
| `style A fill:#f96` sem `color:`                                             | Texto claro sobre fundo laranja no modo escuro (ilegível) | **Sempre** junte `fill:`, `stroke:` e `color:`                                    |
| `classDef x fill:var(--...)`                                                 | `Parse error`                                             | Só cores hexadecimais                                                             |
| `A[print(x)]` (parênteses sem aspas)                                         | `Parse error ... got 'PS'`                                | `A["print(x)"]`                                                                   |
| `\"` dentro de rótulo                                                        | Mostra as barras (`\oi\`)                                 | Use `#quot;` ou aspas simples                                                     |
| ``A["`**negrito**`"]`` (markdown string)                                     | Renderiza negrito/itálico                                 | Pode usar                                                                         |
| `<br>` no rótulo                                                             | Quebra a linha                                            | Pode usar (`\n` não funciona)                                                     |
| `[[Wikilink]]` no rótulo                                                     | Texto literal, não vira link                              | Coloque o wikilink no texto da nota                                               |
| `click A "/notas/Python/"`                                                   | Vira link real no site                                    | Pode usar com caminho do site; callbacks JS não rodam                             |

Um diagrama com erro **não quebra o build**: o site mostra a mensagem `Parse error` no lugar do diagrama. Por isso a verificação no preview (abaixo) é obrigatória.

## Qual diagrama usar

| Para mostrar...                            | Tipo           | Palavra-chave       | Referência          |
| ------------------------------------------ | -------------- | ------------------- | ------------------- |
| Etapas em sequência, sem decisão           | Linha do tempo | `timeline TD`       | `timeline.md`       |
| Algoritmo, processo com decisão ou volta   | Fluxograma     | `flowchart`         | `flowchart.md`      |
| Troca de mensagens (cliente/servidor, API) | Sequência      | `sequenceDiagram`   | `sequence.md`       |
| Classes e herança (POO)                    | Classes        | `classDiagram`      | `class-diagram.md`  |
| Tabelas e relacionamentos de banco         | ER             | `erDiagram`         | `er-diagram.md`     |
| Ciclo de vida, máquina de estados          | Estados        | `stateDiagram-v2`   | `state.md`          |
| Cronograma de aulas ou projeto             | Gantt          | `gantt`             | `gantt.md`          |
| Branches e merges do Git                   | Git            | `gitGraph`          | `gitgraph.md`       |
| Mapa mental de um tema                     | Mindmap        | `mindmap`           | `mindmap.md`        |
| Proporções                                 | Pizza          | `pie`               | `pie.md`            |
| Experiência do usuário por etapa           | Jornada        | `journey`           | `journey.md`        |
| Marcos históricos                          | Linha do tempo | `timeline TD`       | `timeline.md`       |
| Matriz 2×2 (urgência × importância)        | Quadrante      | `quadrantChart`     | `quadrant-chart.md` |
| Fluxos com volume (ex.: evasão da turma)   | Sankey         | `sankey-beta`       | `sankey.md`         |
| Séries numéricas (notas por mês)           | XY             | `xychart-beta`      | `xychart.md`        |
| Blocos em grade (camadas de sistema)       | Block          | `block-beta`        | `block.md`          |
| Serviços de nuvem e conexões               | Architecture   | `architecture-beta` | `architecture.md`   |
| Ideia que se discute, com contraponto      | Bússola        | `block-beta`        | `bussola.md`        |

Mais de ~50 nós: divida em vários diagramas. O site tem um botão de ampliar com zoom, mas um diagrama pequeno ainda se lê melhor.

## Exemplos rápidos

Todos os exemplos abaixo foram renderizados no preview deste site.

### Fluxograma

```mermaid
flowchart TD
    A[Início] --> B{Nota >= 7?}
    B -->|Sim| C[Aprovado]
    B -->|Não| D[Recuperação]
    C --> E[Fim]
    D --> E
```

- Direção: `TD`/`TB` (cima → baixo), `LR`, `BT`, `RL`
- Formas: `[retângulo]`, `(arredondado)`, `{losango}`, `[(cilindro)]`, `((círculo))`
- Setas: `-->`, `-.->` (pontilhada), `==>` (grossa), `---` (sem ponta)
- Rótulo na seta: `-->|texto|` ou `-- texto -->`
- Seta pontilhada com rótulo: `A -. texto .-> B`, **com espaços**. Em `-.cifrado.->` o `o` final vira ponta de círculo e some do rótulo, sem erro
- Agrupar: `subgraph UC1[UC1 - Lógica] ... end`

### Sequência

```mermaid
sequenceDiagram
    participant N as Navegador
    participant S as Servidor
    participant B as Banco
    N->>S: GET /alunos
    activate S
    S->>B: SELECT * FROM aluno
    B-->>S: linhas
    S-->>N: JSON
    deactivate S
```

- Setas: `->>` (chamada), `-->>` (resposta), `-)` (assíncrona)
- Blocos: `loop`, `alt`/`else`, `opt`, `par`/`and`, `critical`
- Notas: `Note right of N: texto`, `Note over N,S: texto`

### Classes

```mermaid
classDiagram
    class Animal {
        +String nome
        +emitirSom() void
    }
    class Cachorro {
        +buscar() void
    }
    Animal <|-- Cachorro : herda
```

- Visibilidade: `+` público, `-` privado, `#` protegido, `~` pacote
- Relações: `<|--` herança, `*--` composição, `o--` agregação, `-->` associação

### ER

```mermaid
erDiagram
    ALUNO ||--o{ MATRICULA : faz
    TURMA ||--o{ MATRICULA : recebe
    ALUNO {
        int id PK
        string nome
        string email UK
    }
```

- Cardinalidade: `||--o{` (1 para N), `||--||` (1 para 1), `}o--o{` (N para N)
- Atributo: `tipo nome PK|FK|UK`

### Estados

```mermaid
stateDiagram-v2
    [*] --> Rascunho
    Rascunho --> Publicada : draft false
    Publicada --> Rascunho : draft true
    Publicada --> [*]
```

### Gantt

```mermaid
gantt
    title Cronograma da UC1
    dateFormat YYYY-MM-DD
    section Fundamentos
    Variáveis      :a1, 2026-02-02, 2d
    Condicionais   :a2, after a1, 2d
    section Prática
    Projeto        :crit, after a2, 5d
```

- Tarefa: `nome :id, início, duração` ou `nome :after id, duração`
- Modificadores: `done`, `active`, `crit`, `milestone`

### Quadrante

Cada eixo vai do extremo **baixo** ao **alto** de uma mesma grandeza:

```mermaid
quadrantChart
    title Prioridade das tarefas
    x-axis Pouco urgente --> Muito urgente
    y-axis Pouco importante --> Muito importante
    quadrant-1 Fazer agora
    quadrant-2 Agendar
    quadrant-3 Eliminar
    quadrant-4 Delegar
    Prova: [0.85, 0.9]
    Leitura: [0.3, 0.75]
    Redes sociais: [0.2, 0.15]
```

### Architecture

```mermaid
architecture-beta
    group nuvem(cloud)[Nuvem]
    service web(server)[Servidor web] in nuvem
    service db(database)[Banco] in nuvem
    web:R --> L:db
```

- Conexão: `{id}:{L|R|T|B} {seta} {L|R|T|B}:{id}`
- Setas: `-->` e `<--` (uma ponta), `<-->` (duas pontas), `--` (sem ponta)
- Ícones padrão: `cloud`, `database`, `disk`, `internet`, `server`

Os demais tipos (gitGraph, mindmap, pie, journey, timeline, sankey, xychart, block) estão nas respectivas referências.

## Cores que funcionam nos dois temas

Sem estilo nenhum, o diagrama já segue a paleta do site no modo claro e no escuro. Para destacar um nó, defina **as três** propriedades:

```mermaid
flowchart LR
    A[Entrada] --> B[Processamento] --> C[Saída]
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class B destaque
```

- Prefira `classDef` + `class` a vários `style`.
- Use fundo claro com texto escuro (como acima): fica legível nos dois temas.
- Só cores hexadecimais; `var(--...)` dá `Parse error`.

## Fluxo de publicação

1. Escreva o bloco na nota (pasta pública: `notas/`, `turmas/`, `Formacao/`...; nunca em `private/` nem em `gemini-scribe/`).
2. Rótulos com `( ) [ ] { } : ; -> "` vão entre aspas duplas: `A["texto (com) símbolos"]`.
3. Coloque um parágrafo antes do diagrama dizendo o que ele mostra. Isso ajuda o aluno e quem usa leitor de tela. Para acessibilidade, acrescente `accTitle:` e `accDescr:` no fluxograma.
4. Verifique no preview, porque um erro não quebra o build:
   - Suba o preview com a skill `quartz-cli` (config `quartz-serve` em `.claude/launch.json`, `http://localhost:8080`).
   - Abra a página e procure no DOM: `document.querySelectorAll('.pele-error')` precisa voltar vazio, e cada `div.mermaid` precisa ter um `<svg>`.
   - Alterne o tema claro/escuro e confira se o texto dos nós com estilo continua legível.
5. Não rode `npx quartz sync`. Publicar é `git push origin v5`, com confirmação do usuário.

## Erros comuns

| Sintoma                             | Causa                                                        | Correção                                        |
| ----------------------------------- | ------------------------------------------------------------ | ----------------------------------------------- |
| `Parse error ... got 'PS'`          | Parênteses sem aspas: `A[f(x)]`                              | `A["f(x)"]`                                     |
| `Parse error` em `classDef`         | `var(--cor)` no estilo                                       | Cor hexadecimal                                 |
| Texto do nó some no modo escuro     | `fill:` sem `color:`                                         | Sempre `fill` + `stroke` + `color`              |
| Mudei o `theme` e nada aconteceu    | Pele ignora `init`/temas                                     | Use `classDef`                                  |
| Aparece `\oi\` no rótulo            | `\"` não é escape                                            | `#quot;oi#quot;`                                |
| `Linha 1\nLinha 2` literal          | `\n` não quebra linha                                        | `<br>`                                          |
| Wikilink no nó não clica            | Rótulo é texto                                               | Link no texto da nota, ou `click A "/caminho/"` |
| Nó com ID numérico se comporta mal  | ID começando com número                                      | IDs com letras: `n1`, `a1`                      |
| Rótulo de seta perde a última letra | `-.texto terminado em o.->`: o `o` é lido como ponta de seta | Espaços: `-. texto .->`                         |

## Quando o motor mudar

As regras da seção "Motor" valem para `diagramRenderer: "pele"`. Se uma atualização do plugin trocar o motor (o padrão está em `node_modules/@quartz-community/obsidian-flavored-markdown/package.json`, campo `diagramRenderer`, e pode ser sobrescrito em `quartz.config.yaml`), refaça os testes: crie uma nota temporária com um diagrama de cada linha da tabela "Motor", veja no preview e apague a nota depois.
