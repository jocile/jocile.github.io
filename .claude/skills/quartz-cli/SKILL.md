---
name: quartz-cli
description: Opera a CLI do Quartz v5 neste site (jocile.com) com segurança — preview local, build de checagem, links quebrados, instalação/atualização/configuração de plugins, diagnóstico e upgrade do Quartz. Use sempre que o usuário quiser ver o site localmente, testar o build antes do push, mexer em plugins (adicionar, remover, ativar, configurar, atualizar), investigar por que o deploy quebrou, atualizar o Quartz ou rodar qualquer comando `npx quartz`, mesmo que ele não diga "CLI" ou "Quartz" explicitamente (ex.: "quero ver como ficou o site", "atualiza os plugins", "o deploy falhou").
---

# Quartz CLI neste projeto

Este repositório é um jardim digital Quartz v5 publicado no GitHub Pages pela branch `v5`
(workflow `.github/workflows/deploy.yml`). O conteúdo vem de um vault Obsidian em `content/`,
que tem pastas que **não podem ser publicadas** (`content/private/`, `content/gemini-scribe/`),
protegidas pelo `.gitignore` e pelo `ignorePatterns` do `quartz.config.yaml`.

A referência completa de comandos e flags está em `references/cli-reference.md`.
Leia-a quando precisar de uma flag que não aparece aqui.

## Antes de qualquer comando: checar a versão

A documentação oficial acompanha a versão mais nova do Quartz, mas o projeto pode estar atrás
(em 2026-12 estava na 5.0.0 e a doc descrevia a 5.5.0). Um subcomando que não existe na
versão instalada não dá erro claro: em `plugin`, ele simplesmente mostra o painel de status.

Rode `npx quartz --version` uma vez por sessão e aplique a regra abaixo.

Regra de decisão quando a versão instalada é mais antiga que a documentada: quando o comando pedido não existir na versão instalada, avisar e oferecer `npx quartz upgrade`, seguindo o fluxo de upgrade da skill.

Sinal de que o comando não existe: a saída não corresponde ao que foi pedido. Exemplo: `npx quartz plugin doctor` devolve a lista de plugins em vez de um diagnóstico. Nesse caso, não interprete a saída como resultado do comando pedido.

## Proibido neste projeto: `npx quartz sync`

Não rode `sync`, nem com flags, e não sugira ao usuário. Ele faz `git add .` (tudo, confiando
só no `.gitignore` para não subir notas privadas) e termina com **force push** (`git push -uf`),
que apaga commits feitos em outro aparelho ou pelo GitHub. Use o fluxo normal do git:
commit dos arquivos certos e `git push origin v5`, com confirmação do usuário antes do push,
porque o push publica o site.

## Tarefas comuns

### Ver o site localmente

```powershell
npx quartz build --serve
```

Abre em `http://localhost:8080` e recarrega ao salvar. Rode em segundo plano e abra no navegador
do app. É só para pré-visualização — o site real é gerado pelo GitHub Actions.

### Checar o build antes do push

```powershell
npx quartz plugin install && npx quartz build -v
```

Reproduz o que o CI faz. Na saída do `-v`, procure links para páginas inexistentes e plugins
que falharam. No CI (variável `CI` definida) uma falha de plugin derruba o deploy, enquanto
localmente vira só aviso — por isso trate avisos de plugin como erros.

### Deploy quebrado

Investigue antes de mexer em qualquer coisa — reenviar tudo raramente resolve.

1. **Leia o log do GitHub Actions.** O `gh` deste clone aponta por padrão para o `upstream`
   (o Quartz original) e responde 404; passe o repositório explicitamente:

   ```powershell
   gh run list -R jocile/jocile.github.io --limit 5
   gh run view <id> -R jocile/jocile.github.io --log-failed
   ```

2. **Leia o log de instalação de plugins, mesmo com o job verde.** Na CLI 5.0, um plugin que
   falha ao instalar vira só aviso: o passo termina com código 0, o `--log-failed` não mostra
   nada e o site sai com a versão antiga do plugin (ou sem ele). Procure a falha no log completo:

   ```powershell
   gh run view <id> -R jocile/jocile.github.io --log | Select-String "Cache (restored|not found)|cloning|updating to|failed|Installed \d+ plugin"
   ```

   - O esperado é `✓ Installed N plugin(s)`; `Installed N plugin(s), M failed` é problema.
   - `updating to <commit>` seguido de `failed to update` indica uma pasta vinda de cache
     antigo: o Quartz 5.0 faz `git fetch --depth 1` + `reset --hard <pin>`, e o pin não é
     baixado. Por isso o `deploy.yml` usa só cache exato (`plugins-v2-<hash do lockfile>`, sem
     `restore-keys`) — não reintroduza o `restore-keys`. Se o cache salvo estiver estragado,
     troque o prefixo da chave (`v3`) para descartá-lo.
   - Se o passo "Install Quartz plugins" aparecer como pulado, houve cache exato: confira o
     log do deploy anterior que salvou essa chave.

   Rode essa checagem também depois de qualquer push que altere o `quartz.lock.json`.

3. **Compare config e lockfile.** O CI usa o hash do `quartz.lock.json` como chave do cache de
   plugins e pula a instalação quando acha cache. Um plugin ativo no `quartz.config.yaml` que
   não está no lockfile pode nunca ser instalado no CI. Para cada `source: github:...` ativo no
   config, procure o nome no lockfile; se faltar, a correção é
   `npx quartz plugin install --from-config` (altera o lockfile — siga o roteiro de plugins abaixo).
   Não troque a fonte do `article-title` para o pacote npm: a versão 0.1.0 publicada não tem
   o componente `ArticleTitle` (há um comentário no config explicando).
4. **Reproduza localmente** com a checagem de build acima, usando `$env:CI = "1"` antes do build
   para que falhas de plugin se comportem como no CI.

### Plugins

Comandos que **só leem**: `plugin`, `plugin list`, `plugin config <nome>`, `install --dry-run`,
`doctor` (sem `--fix`). Rode à vontade.

Comandos que **alteram `quartz.config.yaml` ou `quartz.lock.json`**: `add`, `remove`, `enable`,
`disable`, `config --set/--unset`, `install --latest`, `install --from-config`, `doctor --fix`,
`prune`. Antes deles:

1. confira `git status` — o config e o lockfile devem estar sem alterações pendentes, para que
   o diff mostre só o que o comando mudou;
2. depois, mostre `git diff quartz.config.yaml quartz.lock.json` ao usuário;
3. lembre que o lockfile precisa ir no commit: o cache de plugins do CI usa o hash dele.

### Atualizar o Quartz

`npx quartz upgrade` puxa `upstream/v5` e faz merge. Antes:

1. árvore de trabalho limpa e tudo commitado (o merge pode gerar conflitos);
2. avise que `npx quartz restore` recupera só o `content/`, não config nem plugins —
   o ponto de volta real é o commit anterior.

Depois, rode a checagem de build acima e mostre o CHANGELOG que o upgrade imprimiu.

## Outros comandos

- `create`: não use aqui — aplicar template sobrescreve o `quartz.config.yaml` inteiro.
- `tui`: interativo, exige Bun; o assistente não consegue operar. Indique ao usuário se ele pedir.
- `info`: útil para relatar bug; só leitura.

## No Windows

Os comandos acima funcionam no PowerShell 7+, onde `&&` só roda o segundo comando se o
primeiro der certo. Não troque por `;`: aí o build rodaria mesmo com a instalação falhando.
