---
title: Metodologias de organização
description: "Como o PARA, o Johnny.Decimal e o Zettelkasten se completam no Obsidian, e quando um só já basta."
date: '2026-08-18'
draft: false
tags:
  - metodo
  - metodo/organizacao
aliases:
  - notas/obsidian/metodologias-de-organizacao
Parent: "[[Ferramentas para pensar]]"
Friend: "[[Zettelkasten]]"
Challenger: "[[Ligar ideias]]"
Child:
  - "[[Metodo PARA]]"
  - "[[Sistema Johnny.Decimal.md]]"
---

> [!abstract] Resumo
> Cada método resolve um problema: o **PARA** separa o que está em uso, o **Johnny.Decimal** dá endereço às pastas e o **Zettelkasten** liga ideias. Dá para combinar os três, mas comece por **um**.

## Veja funcionando

Você vai preparar uma aula sobre laços de repetição e quer guardar três coisas:

| O que você tem | Pergunta | Método | Onde fica |
| --- | --- | --- | --- |
| O plano da aula de sexta | Estou usando agora? | [[Metodo PARA\|PARA]] | Projetos |
| O comprovante do curso que você fez | Como acho isto daqui a um ano? | [[Sistema Johnny.Decimal.md\|Johnny.Decimal]] | `22.02 Certificados` |
| "O aluno entende o laço quando o executa no papel" | Com que ideia isto conversa? | [[Zettelkasten]] | Uma nota, ligada a outras |

## A bússola desta ideia

No centro da [[Bussola de ideias|bússola]] está a afirmação que esta nota defende:

```mermaid
block-beta
    columns 3
    space norte["DE ONDE VEM?<br><br>A técnica importa mais que o aplicativo"] space
    oeste["O QUE APOIA?<br><br>Arquivo se procura, ideia se liga"] ideia(["Cada método resolve um problema"]) leste["O QUE CONTESTA OU FALTA?<br><br>Regras demais fazem parar de anotar"]
    space sul["AONDE LEVA?<br><br>Começar por um só método"] space
    norte --> ideia
    ideia --> sul
    classDef centro fill:#e9ecef,stroke:#495057,color:#212529,stroke-width:3px
    classDef origem fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    classDef apoio fill:#dcefdc,stroke:#3d7a45,color:#14331a,stroke-width:2px
    classDef contra fill:#f9dcdc,stroke:#a33a3a,color:#3f1010,stroke-width:2px
    classDef destino fill:#f6ead2,stroke:#a8742a,color:#3d2a0c,stroke-width:2px
    class ideia centro
    class norte origem
    class oeste apoio
    class leste contra
    class sul destino
```

## Por qual começar

| O que incomoda você | Comece por |
| --- | --- |
| Há coisa antiga misturada com o trabalho de hoje | [[Metodo PARA\|PARA]] |
| Você sabe que guardou, mas não acha | [[Sistema Johnny.Decimal.md\|Johnny.Decimal]] |
| Você anota muito e não usa o que anotou | [[Zettelkasten]] |

## Os três juntos no Obsidian

As pastas seguem o PARA, com a numeração do Johnny.Decimal. As ideias ficam em uma pasta só e se organizam por links.

> [!example]- Uma estrutura de pastas
>
> ```text
> 10-19 Projetos
>   11 Trabalho
>     11.01 Lançamento do site
>   12 Estudos
>     12.05 Curso de inglês
> 20-29 Áreas
>   21 Saúde
>     21.01 Treinos
>   22 Finanças e documentos
>     22.02 Certificados
> 30-39 Recursos
>   31 Leituras
>     31.01 Notas de leitura
>   32 Ideias
>     32.01 Notas permanentes
> 40-49 Arquivo
>   41 Projetos concluídos
>     41.01 Projetos de 2023
> ```

> [!example]- O caminho de uma ideia
>
> 1. Você trabalha no projeto `11.01`.
> 2. Lê um artigo e anota o que entendeu em `31.01`, com a fonte.
> 3. Da leitura, escreve uma ideia sua em `32.01`.
> 4. Na nota do projeto, põe só o link para a ideia.
>
> Quando houver muitas ideias sobre um tema, crie uma nota que liste os links delas. Ela se chama **mapa de conteúdo** (_MOC_, de _Map of Content_).

> [!tip]- Plugins que ajudam
>
> - **Templater:** cria notas a partir de um modelo.
> - **Dataview:** lista sozinho os projetos ativos.
> - **Periodic Notes:** abre a nota do dia, para as anotações rápidas.
>
> Veja outros em [[Plugins do Obsidian]].

> [!warning] Quando complicar atrapalha
>
> - **Três sistemas dão trabalho.** Se você passa mais tempo arrumando do que usando as notas, tire um.
> - **O PARA muda a nota de pasta** quando o projeto acaba; o Johnny.Decimal quer endereço fixo. Juntos, um projeto concluído ganha outro número.

## Pratique

- [ ] Escolha, na tabela, o que mais incomoda você.
- [ ] Use só aquele método por duas semanas.
- [ ] Anote o que ainda fez falta. Só então pense em somar outro.

## Conexões

- ⬆️ **De onde vem:** [[Ferramentas para pensar]], porque o método vem antes do aplicativo
- ⬅️ **Apoia:** [[Zettelkasten]], que mostra por que ideia pede link, e não pasta
- ➡️ **Contesta:** [[Ligar ideias|Como ligar ideias]], que alerta para o excesso de pastas e regras
- ⬇️ **Leva a:** [[Metodo PARA|PARA]] e [[Sistema Johnny.Decimal.md|Johnny.Decimal]], os dois que cuidam das pastas

## Referências

- [I Built a Second Brain That Organises Itself](https://www.youtube.com/watch?v=g8hmAjogElQ), vídeo com os métodos combinados (em inglês)
