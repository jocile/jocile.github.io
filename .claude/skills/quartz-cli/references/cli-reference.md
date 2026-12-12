# Referência da CLI do Quartz v5

Fonte: <https://quartz.jzhao.xyz/cli/> (documentação da v5.5.0, lida em 2026-12-12).
Os nomes de flags são exatos; as descrições foram resumidas.

## Sumário

- [Flags globais](#flags-globais)
- [build](#build)
- [plugin](#plugin)
- [upgrade / restore](#upgrade--restore)
- [sync](#sync)
- [create](#create)
- [tui](#tui)
- [info](#info)
- [Comandos antigos de plugin](#comandos-antigos-de-plugin)

## Flags globais

| Flag | Padrão | Significado |
|---|---|---|
| `--directory` / `-d` | `content` | Pasta de conteúdo |
| `--verbose` / `-v` | `false` | Log detalhado |
| `--concurrency` / `-c` | nº de núcleos | Workers em paralelo |

Atenção: `-c` minúsculo é concorrência; `-C` maiúsculo é `--config`.

## build

| Flag | Padrão | Significado |
|---|---|---|
| `--config` / `-C` | `quartz.config.yaml` | Arquivo de configuração |
| `--output` / `-o` | `public` | Pasta de saída |
| `--serve` | `false` | Servidor de desenvolvimento (implica `--watch`) |
| `--watch` | `false` | Reconstrói ao salvar, sem servidor |
| `--port` | `8080` | Porta do servidor |
| `--wsPort` | `3001` | Porta do WebSocket de hot reload |
| `--baseDir` | `""` | Prefixo de caminho do servidor |
| `--remoteDevHost` | `""` | Host do WebSocket fora do localhost |
| `--bundleInfo` | `false` | Análise do bundle do esbuild |

Com `-v`, o build lista os plugins na ordem de execução, o layout por tipo de página,
**todo link para página inexistente** (inclusive rascunhos) e cada arquivo emitido.

Variável `CI` definida: plugin que falha ao carregar ou exige Quartz mais novo derruba o build.
`QUARTZ_ALLOW_BROKEN_PLUGINS=1` e `QUARTZ_ALLOW_INCOMPATIBLE_PLUGINS=1` liberam.

O `quartz.lock.json` é lido da mesma pasta do config.

## plugin

Fontes: pacote npm (`@quartz-community/graph`), GitHub (`github:dono/repo`, `dono/repo`,
`#ref` para branch/tag) ou pasta local (`./plugin`, instalada por symlink).
Plugins npm do `package.json` ficam em `node_modules/`; os demais em `.quartz/plugins/`,
fixados no `quartz.lock.json`. Se estiver nos dois, o `package.json` vence.

Todos os subcomandos aceitam `--config` / `-C` e saem com código ≠ 0 em falha.

| Subcomando | Efeito | Altera arquivos? |
|---|---|---|
| *(nenhum)* | Painel: fonte, versão, ativado, atualização disponível | não |
| `list` | Pins do lockfile, plugins npm, entradas do config não instaladas | não |
| `add <fonte>` | Instala, fixa no lockfile e adiciona ao config | config + lock |
| `remove <nome>` | Remove do config (e de `.quartz/plugins/` e do lock, se git/local) | config + lock |
| `install [nomes..]` | Instala os pins exatos do lockfile | lock (se ausente) |
| `install --from-config` | Sincroniza com o config: instala faltantes, poda órfãos | lock |
| `install --latest` | Busca a versão mais nova em vez do pin | lock |
| `install --clean` | Restaura só plugins cuja pasta sumiu | não |
| `install --dry-run` | Só mostra o que faria | não |
| `enable` / `disable <nome>` | Liga/desliga no config, preservando comentários | config |
| `config <nome>` | Mostra opções atuais e padrões | não |
| `config <nome> --set k=v` | Define opção (JSON quando possível; `a.b=2` para aninhar) | config |
| `config <nome> --unset k` | Volta ao padrão | config |
| `doctor` | Checagem só de leitura; sai com 1 em erro | não |
| `doctor --fix` | Migra opções de plugins que viraram nativos para `configuration` | config + lock |
| `prune [--dry-run]` | Remove plugins instalados que não estão no config | `.quartz/plugins` |

`add --as <nome>` instala um segundo plugin de mesmo nome com outro nome.
Fonte com subpasta: editar o config com `source: { repo, subdir, ref, name }` e rodar
`install --from-config` (o `add` só aceita fonte em texto).
Máquina com pouca memória: `-c 1` ou `-c 2`.

## upgrade / restore

`npx quartz upgrade` (alias `update`):

1. faz backup do `content/` num cache local;
2. puxa `upstream/v5` via git;
3. roda `npm install`;
4. mostra o CHANGELOG entre as versões;
5. reinstala plugins do lockfile (pulando os que viraram nativos);
6. roda `plugin doctor`;
7. lista plugins com versão nova.

Conflitos no lockfile são resolvidos sozinhos; os demais ficam marcados pelo git.

`npx quartz restore` copia o `content/` de volta do cache. **Não** restaura config nem plugins.

## sync

Faz, nesta ordem: `git add .` + commit → `git pull --no-rebase --autostash --no-edit
--allow-unrelated-histories` da branch `v5` do `origin` → **`git push -uf`** (force push).
Flags: `--message` / `-m`, `--no-commit`, `--no-pull`, `--no-push`.

## create

Inicializa projeto. Flags: `--template` / `-t` (`default`, `obsidian`, `ttrpg`, `blog`, `docs`),
`--strategy` / `-X` (`new`, `copy`, `symlink`), `--source` / `-s`, `--links` / `-l`
(`absolute`, `shortest`, `relative`), `--baseUrl` / `-b`.
**Aplicar template sempre sobrescreve o `quartz.config.yaml`.**

## tui

`npx quartz tui`: interface no terminal para plugins, layout e configurações.
Exige o runtime Bun e o plugin `github:quartz-community/tui`. Grava direto no
`quartz.config.yaml`. É interativa: o assistente não consegue operá-la.

## info

`npx quartz info`: versão do Quartz (com estado do git), Node/npm/SO, config, plugins
com versão e compatibilidade, em Markdown pronto para relato de bug.

## Comandos antigos de plugin

Ainda funcionam com aviso de descontinuação:
`plugin restore` → `install --clean` · `plugin update` → `install --latest` ·
`plugin check` → `install --latest --dry-run` · `plugin resolve` → `install --from-config`.
