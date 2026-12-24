---
title: Cadastro de alunos em Java
date: 2026-12-24
draft: false
tags:
  - projetos/nota
  - java
tecnologias: Java 17, Swing e Maven
atualizado: 2026-12-24
repositorio: https://github.com/jocile/escola
turmas:
  - "[[turmas/programador de sistema/index|Programador de Sistemas (sugerido)]]"
description: Um cadastro de alunos com janela e arquivo de texto, com um exercício de Git e outro de Python tirados do próprio projeto.
---

> [!abstract] O projeto
> Um programa de janela para cadastrar alunos, que guarda os dados em um arquivo de texto. Foi construído em passos pequenos, um commit por funcionalidade. Código em [jocile/escola](https://github.com/jocile/escola).

![[escola-cadastro-de-alunos.png]]

> [!warning] Projeto de estudo
> Uma versão antiga apagava os alunos ao salvar. O defeito já foi corrigido, continua no histórico do Git e é o ponto de partida dos exercícios. Não use com dados reais.

## Como executar

É preciso ter o JDK 17 e o Maven. Testado no Windows:

```bash
git clone https://github.com/jocile/escola.git
cd escola
mvn package
java -jar target/escola-1.0-SNAPSHOT.jar
```

Rode dentro da pasta do projeto: o programa lê e grava o `Alunos.txt` ali. Sem o arquivo, ele começa com a lista vazia.

## Organização e decisões

| Pacote | Responsabilidade |
| --- | --- |
| `visao` | a janela, feita com Swing no editor visual do NetBeans |
| `entidades` | `Aluno`, `Professor` e `Disciplina` (as duas últimas ainda sem tela) |
| `dao` | leitura e gravação do arquivo: a classe abstrata `DAO` e a `AlunoDAO` |

- Java 17 com Swing, sem biblioteca externa.
- O arquivo separa os campos por `;`, com uma linha de cabeçalho.

## Use em aula

**Turma:** [[turmas/programador de sistema/index|Programador de Sistemas]].

### Em Python: um cadastro que não perde dados

Junto da aula [[uc1.17 - Exercicios com Manipulação de arquivos]]. Tempo estimado: 1h30. Pré-requisitos: dicionários, funções e [[Arquivos txt com Python]].

Parta do seu [[Desafio cadastro de alunos]] e faça o programa carregar os alunos ao abrir e gravar a cada mudança.

- [ ] **Pronto quando**, com três alunos no arquivo, você abre o programa, cadastra mais um, fecha, abre de novo e vê os quatro.
- [ ] **Pronto quando** um aluno excluído continua fora da lista depois de reabrir.
- [ ] **Pronto quando** o programa abre sem erro mesmo sem o arquivo.

### Em Git: ache o commit que quebrou

Junto da aula [[uc3.08 - Executando testes e registrando defeitos]]. Tempo estimado: 1h. Consulte [[Comandos git e GitHub]].

```bash
git switch --detach 29bf8f1
javac -encoding UTF-8 -d target/classes $(find src -name '*.java')
java -cp target/classes com.jocile.escola.Escola
```

Os comandos usam o Git Bash. Cadastre um aluno e veja o que ficou no `Alunos.txt`: ali os antigos continuam, e só o cabeçalho some, que é outro defeito. Antes de testar outro commit, desfaça a mudança nos dados com `git restore Alunos.txt` e compile outra vez.

- [ ] Compare com a versão com defeito (`git switch --detach dad18f7`) e use `git bisect start dad18f7 29bf8f1` para achar o culpado. **Pronto quando** você mostra o commit e explica, com `git show`, por que os alunos somem.

## Origem e licença

Projeto de estudo de Jocilé Serra, de junho de 2023. Licença MIT.
