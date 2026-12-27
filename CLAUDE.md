# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O que é este repositório

Jardim digital de Jocile (professor do Senac) publicado em **jocile.com**, construído com **Quartz v5.5.0** (fork do `jackyzha0/quartz`). O código do Quartz fica em `quartz/`; o conteúdo é um **vault Obsidian** em `content/`. Responda e escreva conteúdo em pt-BR, mantendo termos técnicos padrão da indústria em inglês.

## Comandos

Node `v24.18.0` (fixado em `.node-version`, usado também pelo CI).

```powershell
npx quartz build --serve      # preview local em http://localhost:8080 (config "quartz-serve" em .claude/launch.json)
npx quartz build              # build de checagem, gera public/
npx quartz plugin install     # instala os plugins fixados em quartz.lock.json em .quartz/plugins
npm run check                 # tsc --noEmit + prettier --check
npm run format                # prettier --write
npm test                      # tsx --test (testes *.test.ts em quartz/)
npx tsx --test quartz/components/Head.test.ts   # um único teste
python scripts/quartz-format.py content/ --dry-run   # valida/normaliza frontmatter das notas
```

Para qualquer operação da CLI do Quartz (preview, plugins, upgrade, deploy quebrado) use a skill do projeto **`quartz-cli`** (`.claude/skills/quartz-cli/`), que tem a referência de comandos e os fluxos seguros.

### Regras de publicação

- **Nunca rode nem sugira `npx quartz sync`**: faz `git add .` e force push.
- O deploy é automático em todo push para a branch **`v5`** (`.github/workflows/deploy.yml` → GitHub Pages). Push = publicar o site, então confirme com o usuário antes de `git push origin v5`.
- O CI usa `fetch-depth: 0` porque o plugin `created-modified-date` lê datas do git; o cache de `.quartz/plugins` é só por chave exata do `quartz.lock.json` (sem `restore-keys`, de propósito). Para invalidar o cache, troque o prefixo `plugins-vN` na chave.

## Arquitetura

- **`quartz.config.yaml`** é a configuração real (tema, paleta creme/azul, plugins, layout por tipo de página). Os plugins são pacotes `@quartz-community/*` ou `github:...`, com versões fixadas em `quartz.lock.json`; `order` define a ordem de transformação e `layout.position/priority` a posição no layout. Há comentários explicando decisões (ex.: `article-title` vem do GitHub porque o pacote npm está quebrado; `@quartz-themes/core` fica desligado porque sobrescreve a paleta e as cores dos callouts). Preserve esses comentários.
- **`quartz/styles/custom.scss`** concentra os ajustes visuais do site (cards, callouts por grupo de cor, modo escuro). As cores-base vêm de `configuration.theme.colors` no YAML.
- **`docs/`** é a documentação oficial do Quartz (servida com `npm run docs`), mais `docs/plano-melhorias-design.md`, o plano de design do site.

### Conteúdo (`content/`)

- **Nunca publicar** `content/private/` e `content/gemini-scribe/`: estão no `.gitignore` e no `ignorePatterns`. Não mova notas de lá para pastas públicas nem crie links que as exponham. `publishAssets: "referenced"` faz só os anexos usados por páginas publicadas irem para o site.
- Pastas principais: `notas/` (base técnica por tecnologia: Python, IA, UX…), `turmas/` (aulas por curso, organizadas em Unidades Curriculares), `Formacao/` (trilhas de estudo), `teologia/`, `projetos/`. Cada pasta usa um `index.md` como página de navegação.
- **Aulas** seguem o padrão `ucN.NN - Título.md` com frontmatter `title`, `date`, `draft`, `tags` (ex.: `logica/aulas/uc1`), `description`, `uc`, `aula`. Para criar aulas novas use a skill `aula-publicavel-quartz`; para revisar frontmatter/wikilinks, `obsidian-quartz-formatter`.
- `draft: true` esconde a nota. Aulas com data futura e `draft: false` já ficam visíveis no site.
- As tabelas nos `index.md` das turmas são geradas pelo plugin **Dataview Serializer** do Obsidian (blocos `<!-- QueryToSerialize -->` / `<!-- SerializedQuery -->`). A tabela abaixo deles é saída gerada: atualize-a no Obsidian ou mantenha o mesmo formato à mão, sem apagar os comentários.
- **Exceção: `turmas/logica de programacao/index.md`** lista as aulas com uma **base** (bloco `base`) e `cssclasses: [trilha]`. Quem monta a lista é o Quartz, a cada build, a partir de `uc`, `aula`, `date`, `title` e `draft` de cada aula; não escreva a tabela à mão. Os blocos saem do número da aula, na fórmula `Bloco`. O total de aulas, as horas e as datas do topo são texto: atualize-os se a turma mudar.
- **Novidades** (`novidades.md` e a seção da página inicial) são bases montadas a cada build; não escreva a lista à mão. A área é a pasta e a data vem só do frontmatter: `date` para nota nova e `updated: AAAA-MM-DD` quando o **conteúdo** de uma nota publicada mudar de verdade (correção, trecho novo). Não preencha `updated` em formatação, tags, links ou mudança de pasta. Nota sem nenhuma das duas não aparece.
- `note-properties` só exibe as propriedades listadas em `includedProperties` no YAML (ex.: `Carga-horária`, `Período`, `status`); propriedades novas precisam ser adicionadas lá para aparecer.

### Convenções do vault (de `content/gemini-scribe/AGENTS.md`)

- Sintaxe Obsidian: `[[WikiLinks]]` (resolução `shortest`), callouts (`> [!nota]`, `[!info]`, `[!tip]`…), Mermaid e diagramas **Excalidraw** (plugin `obsidian-plugin-excalidraw`). Ao criar ou atualizar notas de estudo, procure um `.excalidraw` relacionado para referenciar.
- Conecte conceitos de `notas/` aos planos de aula em `turmas/` com wikilinks.
- **Conexões pela bússola, em toda nota criada ou revisada** (menos `index.md`): siga a skill `bussola-ideias` e, no fim, rode `python -X utf8 scripts/curadoria/bussola.py "<nota>" --gravar`, que copia as ligações do texto para as propriedades do K-Plex.
- Conteúdo de ensino deve seguir a estrutura de Unidades Curriculares (UCs). Em Python/IA, prefira exemplos de código práticos e ferramentas de automação.
- Estilo de escrita: técnico, mas didático (o autor é professor).
