---
title: Método PARA
description: "Quatro pastas para separar o que você usa agora do que só quer guardar."
date: '2026-08-18'
draft: false
tags:
  - metodo
  - metodo/organizacao
aliases:
  - notas/obsidian/metodo-para
Parent: "[[Metodologias de organizacao]]"
Friend: "[[Sistema Johnny.Decimal.md]]"
Challenger: "[[Zettelkasten]]"
Child: "[[Obsidian]]"
---

> [!abstract] Resumo
> O **PARA** organiza os arquivos pelo **uso**, e não pelo assunto. São quatro pastas: Projetos, Áreas, Recursos e Arquivo. O nome vem das iniciais em inglês, e o autor é Tiago Forte.

## Veja funcionando

Quatro notas sobre o mesmo assunto, Python, vão para lugares diferentes:

| Nota | Pasta | Por quê |
| --- | --- | --- |
| Slides da aula de sexta | **Projetos** | Tem objetivo e data |
| Diário da turma | **Áreas** | É responsabilidade contínua |
| Artigo sobre `asyncio` | **Recursos** | Interessa, mas não há prazo |
| Aulas da turma que já se formou | **Arquivo** | Acabou, e pode servir de consulta |

Uma pasta "Python" juntaria as quatro, e os slides de sexta ficariam perdidos no meio.

## Em que pasta entra

```mermaid
flowchart TD
    A["Nova nota"] --> B{"Serve a algo com<br>objetivo e fim?"}
    B -->|sim| P["PROJETOS"]
    B -->|não| C{"É responsabilidade<br>contínua?"}
    C -->|sim| R["ÁREAS"]
    C -->|não| D{"Ainda me<br>interessa?"}
    D -->|sim| S["RECURSOS"]
    D -->|não| T["ARQUIVO"]
```

> [!info] Projeto ou área?
> **Projeto** termina: "concluir o curso de inglês". **Área** continua: "saúde", "finanças". Se não dá para dizer quando acaba, é área.

Quando um projeto termina, a pasta inteira vai para o Arquivo. Nada se perde, e o que sobra à vista é o que você está fazendo.

> [!warning] Limites
>
> - **A nota muda de lugar.** Links e programas que usam o caminho da pasta podem quebrar.
> - **A mesma nota serve a dois projetos.** Pasta obriga a escolher uma; link, não.
> - **Projeto sem fim** fica anos em Projetos e atrapalha os outros. Se não acaba, é área.

## Pratique

- [ ] Liste o que você está fazendo agora e que tem fim. Esses são os seus projetos.
- [ ] Crie as quatro pastas e mova só o que é desses projetos.
- [ ] Ponha o resto no Arquivo e tire de lá quando precisar.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **organize pelo uso, não pelo assunto.**

- ⬆️ **De onde vem:** [[Metodologias de organizacao|Metodologias de organização]], que compara este método com os outros
- ⬅️ **Parecido:** [[Sistema Johnny.Decimal.md|Johnny.Decimal]], que também limita as opções para decidir rápido
- ➡️ **Contesta:** [[Zettelkasten]], porque uma ideia serve a vários projetos e não cabe em uma pasta
- ⬇️ **Leva a:** [[Obsidian]], onde dá para criar as quatro pastas hoje

## Referências

- Tiago Forte: [The PARA Method](https://fortelabs.com/blog/para/), do autor do método (em inglês)
