---
title: "Comandos Git e GitHub"
date: 2026-09-17
draft: false
tags:
  - git
  - github
  - programacao
  - comandos
description: "Guia de consulta rápida com os comandos mais comuns do Git para controle de versões e interações com o GitHub."
---

# Comandos Git e GitHub

Git é um controle de versões e GitHub é o repositório na internet. Os comandos a seguir são executados em um terminal de comandos, dentro da pasta onde os arquivos serão monitorados.

## Comandos mais comuns

### Iniciando o controle de versões em uma pasta

- `git init` - inicia um repositório na pasta atual;
- `git config --global user.name "Fulano de Tal"` - Configurar o nome do usuário;
- `git config --global user.email fulanodetal@exemplo.br` - Configurar o email do usuário;
- `git config --global init.defaultBranch main` - define `main` como ramificação padrão dos próximos repositórios (rode antes do `git init`).

Faça pelo menos um commit (veja a próxima seção), porque o primeiro `push` falha em um repositório vazio. Depois acesse o repositório do GitHub, clique em CODE (botão verde), e copie o link;

- `git remote add origin https://github.com/jocile/sistema-bancario.git`
- `git branch -M main`
- `git push -u origin main`

### Controlando as versões dos arquivos

- `git status` - mostra o estado atual do repositório local;
- `git add .` - adiciona todos arquivos pra o controle de versões, o ponto marca todos;
- `git commit -m "Comentário"` - confirma as alterações
- `git push` - envia os commits para o GitHub (o comentário vai no `commit`, não no `push`).

### Clonando um repositório existente

1. Acesse o repositório do GitHub, clique em CODE (botão verde), e copie o link;
2. Abra o terminal dentro da pasta que receberá os arquivos e digite: 
	- `git clone https://github.com/jocile/sistema-bancario.git` - substitua o link pelo link copiado;

## Informações do repositório

- `git status` - estado dos arquivos
- `git status -s` - status mais curto
- `git log` - mostra um histórico dos commits
- `git log --oneline` - simplifica em uma linha
- `git log --oneline --decorate` - mostra para onde os ponteiros do branch estão apontando
- `git log --graph` - desenha um gráfico
- `git log --oneline --graph` - simplifica com um gráfico
- `git log --oneline --decorate --graph --all` - exibindo com algo mais legível e com cores
- `git log -p meus-arquivos` - histórico de arquivos
- `git log --after="MMM DD YYYY"` - histórico a partir de uma data
- `git log --before="MMM DD YYYY"` - histórico antes de uma data
- `git log --author=nome-autor` - histórico do autor
- `git diff` - mostrar diferenças
- `git mergetool` - usa a ferramenta gráfica para resolver conflitos

## Adicionando

- `git add arquivo` - adicionar o arquivo ou diretório para o commit
- `git rm arquivo` - remove o arquivo do stage e do diretório de trabalho
- `git commit -m "Comentário"` - confirma as alterações
- `git commit -v` - inclui as diferenças (diff) da sua alteração
- `git commit -am "comentário"` - adiciona e confirma as alterações dos arquivos já monitorados (arquivos novos ainda precisam de `git add`).

## Desfazendo

- `git checkout arquivo` - remove as modificações no arquivo que ainda não foi adicionado
- `git checkout .` - remove as modificações ainda não foram adicionadas
- `git clean -df` - apaga definitivamente novos arquivos e pastas que não foram adicionados (use `git clean -dn` antes, para ver o que seria apagado)
- `git reset` - tira os arquivos do stage (desfaz o `git add`), sem apagar nada da pasta
- `git revert HEAD` - desfaz o último commit criando um novo commit, sem apagar o histórico
- `git commit --amend` - renomear a mensagem do último commit

## Remoto

- `git remote -v` - visualizar links dos repositórios remotos
- `git remote show origin` - Inspecionar um repositório remoto
- `git remote add origin endereço-no-github` - Adicionar repositório remoto
- `git remote add upstream endereço-no-github` - adicionar repositório remoto original de um fork
- `git clone endereço-no-github` - clonar o projeto do servidor remoto para local
- `git pull origin nome-do-branch` - puxar (trazer) o histórico do servidor remoto
- `git fetch upstream nome-do-branch` - Baixar objetos e referências de outro repositório remoto
- `git push origin nome-do-branch` - empurrar (enviar) o histórico do local para o servidor remoto
- `git remote rm origin` - remove o link do repositório remoto
- `git remote rename nome-atual novo-nome` - renomeia repositório remoto
- `git remote set-url origin http://meu-novo-endereco/meu-projeto.git` - altera o link do remoto
- `git push origin -d minha-branch` - apaga um branch remoto

## Ramificações

- `git branch` - lista os branches locais e marca com `*` o atual
- `git branch -a` - lista todos os branches, locais e remotos
- `git checkout nome-do-branch` - trocar, alternar de branch (muda o projeto para o branch)
- `git checkout main` - voltar ao branch principal (em repositórios antigos, `master`)
- `git branch nome-do-branch` - criar um branch
- `git checkout -b nome-do-branch` - criar um branch e selecioná-lo em apenas um passo (atalho)
- `git reset --hard nome-do-branch` - força o seu branch atual a ficar idêntico ao branch alvo (**descarta** as alterações não commitadas)
- `git branch -d nome-do-branch` - deletar um branch local
- `git push origin --delete nome-do-branch` - deletar um branch remoto (apagar o local não apaga o remoto)
- `git merge nome-do-branch` - une o branch ao branch em que o projeto se encontra
- `git branch -m novo-nome-da-branch` - renomeia o branch;

### Tags

- `git tag` - listar as tags;
- `git show v1.4` - detalhar tag;
- `git tag v1.4-lw` - criar a tag tipo leve;
- `git tag -a v1.4 -m "my version 1.4"` - criar a tag anotada;
- `git tag -a v1.2 9fceb02` - criar uma tag para um commit específico;
- `git push origin v1.5` - enviar a tag para o servidor;
- `git push origin --tags` - enviar todas tags para o servidor;
- `git checkout -b version2 v2.0.0` - criar um branch a partir de uma tag;

## Configurações

Define as variáveis de configuração:

- global - uso global do usuário;
- system - configurações do sistema;
- local - referente ao repositório atual;

Principais comandos:

- `git init` - Para inicializar um repositório;
- `git config --list` - Listando as configurações;
- `git config --list --show-origin` - mostra o caminho da variável;
- `git config --global user.name "Fulano de Tal"` - Configurar o nome;
- `git config --global user.email fulanodetal@exemplo.br` - Configurar o email;
- `git config --global core.editor code` - Configurar o editor, code para VsCode.
- `git config --global init.defaultBranch main` - define  ramificação padrão.

### Credenciais de autenticação

- Acessar o GitHub em Settings, Developer Settings e configurar uma credencial tipo token classic;
- `git config credential.helper cache` - salva a credencial temporariamente na memória (Linux e macOS);
- `git config --global credential.helper store` - salva a credencial permanentemente em um arquivo de **texto puro**, sem criptografia; nunca use em computador compartilhado, como o do laboratório;
- `git config --global credential.helper`  - visualizar variável de configuração global.

## Referências 

- [Livro do Git](https://git-scm.com/book/pt-br/v2)
- [Referência do Git](https://git-scm.com/docs)
- [Resumo](http://devfuria.com.br/git/resumo/)
- [Curso no YouTube](https://www.youtube.com/watch?v=v8-4rI0cJXE&list=PLbEOwbQR9lqzK14I7OOeREEIE4k6rjgIj)
- [Livro Fundamentos de Git](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Gravando-Altera%C3%A7%C3%B5es-em-Seu-Reposit%C3%B3rio)
- [Clonando um repositório](https://docs.github.com/pt/github/getting-started-with-github/fork-a-repo)
- [Comandos que voce precisa conhecer](https://www.treinaweb.com.br/blog/comandos-do-git-que-voce-precisa-conhecer-parte-1/)
- [Curso prático de Git e GitHub - prof. José de Assis](https://www.youtube.com/playlist?list=PLbEOwbQR9lqzK14I7OOeREEIE4k6rjgIj)
- [GitHub como usar - Paula Grangeiro](https://www.youtube.com/watch?v=Q-OgXVDzGRY)
- [Manual](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Obtendo-um-Reposit%C3%B3rio-Git)
- [Pull Request: o que é, como fazer importância no GitHub](https://hub.asimov.academy/blog/pull-request/)
- [[Projeto com Git e Github]]
