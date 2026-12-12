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

O projeto está na **5.5.0** (atualizado em 2026-12-12, Node 24.18.0 local e no CI via
`.node-version`). A documentação oficial acompanha a versão mais nova do Quartz, então o
projeto pode voltar a ficar atrás. Um subcomando que não existe na versão instalada não dá
erro claro: em `plugin`, ele simplesmente mostra o painel de status.

Rode `npx quartz --version` uma vez por sessão e aplique a regra abaixo.

Regra de decisão quando a versão instalada é mais antiga que a documentada: quando o comando pedido não existir na versão instalada, avisar e oferecer `npx quartz upgrade`, seguindo o fluxo de upgrade da skill.

Sinal de que o comando não existe: a saída não corresponde ao que foi pedido. Exemplo (visto na 5.0): `npx quartz plugin doctor` devolvia a lista de plugins em vez de um diagnóstico. Nesse caso, não interprete a saída como resultado do comando pedido.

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

Complete com `npx quartz plugin doctor`: checagem só de leitura que sai com código 1 em erro.
Avisos conhecidos e aceitos neste projeto (não são problemas):

- `@quartz-community/footer: unknown option "links.GitHub Community"` — falso positivo:
  `links` aceita qualquer rótulo, e o link aparece no rodapé.
- O tema `@quartz-themes/core` (`tech001`) está com `enabled: false` de propósito: testado em
  2026-12-12, ele troca a paleta creme/vinho e tira as cores dos callouts. Só ligue com
  pedido do usuário.

### Deploy quebrado

Investigue antes de mexer em qualquer coisa — reenviar tudo raramente resolve.

1. **Leia o log do GitHub Actions.** O `gh` deste clone aponta por padrão para o `upstream`
   (o Quartz original) e responde 404; passe o repositório explicitamente. Filtre pelo
   workflow: um push que mexe no `dependabot.yml` também dispara runs "Dependabot Updates",
   fáceis de confundir com o deploy:

   ```powershell
   gh run list -R jocile/jocile.github.io --workflow deploy.yml --limit 5
   gh run view <id> -R jocile/jocile.github.io --log-failed
   ```

2. **Leia o log de instalação de plugins, mesmo com o job verde.** Na 5.0, um plugin que
   falhava ao instalar virava só aviso (passo com código 0, nada no `--log-failed`, site com a
   versão antiga do plugin). A 5.1+ promete código diferente de zero nesses casos, mas a
   checagem é barata e pega o que o status esconde. Procure no log completo:

   ```powershell
   gh run view <id> -R jocile/jocile.github.io --log | Select-String "Cache (restored|not found)|cloning|updating to|failed|Installed \d+ plugin"
   ```

   - O esperado é `✓ Installed N plugin(s)`; `Installed N plugin(s), M failed` é problema.
   - `updating to <commit>` seguido de `failed to update` indica uma pasta vinda de cache
     antigo: o Quartz 5.0 fazia `git fetch --depth 1` + `reset --hard <pin>`, e o pin não era
     baixado (corrigido na 5.2). O `deploy.yml` mesmo assim usa só cache exato (`plugins-v2-<hash do lockfile>`, sem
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

Como foi feito o upgrade 5.0 → 5.5 (repita o roteiro):

1. branch própria (`upgrade-X.Y`) a partir da `v5` limpa — cada push na `v5` publica;
2. `git merge --no-ff --no-commit upstream/v5` em vez do `npx quartz upgrade`, para revisar
   cada conflito. Política: workflows do upstream ficam removidos (o site usa só o
   `deploy.yml`); `quartz.config.default.yaml`, `quartz/cli/templates/` e `package.json`
   vêm do upstream, com as dependências próprias reaplicadas (`@quartz-themes/tech001`);
   `.node-version` fica com o nosso se atender ao mínimo do Quartz;
3. `npm install`, `npx quartz plugin install`, `npx quartz plugin doctor --fix` e revisão do
   diff do config e do lockfile;
4. build com `$env:CI = "1"` e **compare as páginas geradas com o site no ar**: na 5.5, o
   plugin Excalidraw fixado num commit antigo descartava as páginas de desenho em silêncio
   ("removed by filter ExcalidrawPage"), e só a comparação mostrou;
5. merge na `v5`, push e checagem do log de instalação de plugins do deploy.

## Outros comandos

- `create`: não use aqui — aplicar template sobrescreve o `quartz.config.yaml` inteiro.
- `tui`: interativo, exige Bun; o assistente não consegue operar. Indique ao usuário se ele pedir.
- `info`: útil para relatar bug; só leitura.

## No Windows

Os comandos acima funcionam no PowerShell 7+, onde `&&` só roda o segundo comando se o
primeiro der certo. Não troque por `;`: aí o build rodaria mesmo com a instalação falhando.
