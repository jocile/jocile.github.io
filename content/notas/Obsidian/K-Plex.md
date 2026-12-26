---
title: "K-Plex: a bússola dentro do Obsidian"
date: 2026-12-26
draft: false
tags:
  - obsidian
  - obsidian/plugins
  - metodo/mapa-mental
description: "Como usar o plugin K-Plex para navegar pelas notas do Obsidian e dizer que tipo de ligação existe entre elas."
---

> [!abstract] Resumo
> O **K-Plex** é um plugin do Obsidian que mostra uma nota no centro e as ligadas a ela em volta. Ele aplica a [[Bussola de ideias|bússola de ideias]] às suas notas: **a posição diz qual é a relação**.

## Veja funcionando

No topo da nota _Aula expositiva_, quatro propriedades dizem qual é a relação dela com outras notas:

```yaml
Parent: "[[Metodologias]]"
Friend: "[[Método Cornell]]"
Challenger: "[[Metodologias ativas]]"
Child: "[[Estudo de Caso]]"
```

O K-Plex põe cada nota no lado certo:

```mermaid
block-beta
    columns 3
    space cima["PARENT<br><br>Metodologias"] space
    esquerda["FRIEND<br><br>Método Cornell"] nota(["Aula expositiva"]) direita["CHALLENGER<br><br>Metodologias ativas"]
    space baixo["CHILD<br><br>Estudo de Caso"] space
    cima --> nota
    nota --> baixo
    classDef centro fill:#e9ecef,stroke:#495057,color:#212529,stroke-width:3px
    classDef origem fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    classDef apoio fill:#dcefdc,stroke:#3d7a45,color:#14331a,stroke-width:2px
    classDef contra fill:#f9dcdc,stroke:#a33a3a,color:#3f1010,stroke-width:2px
    classDef destino fill:#f6ead2,stroke:#a8742a,color:#3d2a0c,stroke-width:2px
    class nota centro
    class cima origem
    class esquerda apoio
    class direita contra
    class baixo destino
```

O desenho acima é um esquema. No plugin, as cores são outras, e um clique em qualquer nota a leva para o centro.

## As posições

| Posição     | Campo        | Sem o campo, vai para lá                       |
| ----------- | ------------ | ---------------------------------------------- |
| ⬆️ Acima    | `Parent`     | Nota que cita esta                             |
| ⬇️ Abaixo   | `Child`      | Nota citada por esta                           |
| ⬅️ Esquerda | `Friend`     | Notas que se citam uma à outra                 |
| ➡️ Direita  | `Challenger` | Nada: o contraponto é sempre você quem declara |

> [!info] Ontologia
> É o **vocabulário das ligações**: os tipos de relação que você decide usar. No K-Plex, os nomes podem mudar, inclusive para o português, mas cada um precisa apontar para uma das direções.

> [!tip]- Outros campos que já vêm prontos
>
> | Campo               | Posição            | Sentido                             |
> | ------------------- | ------------------ | ----------------------------------- |
> | `supports`          | Esquerda           | Esta nota dá evidência para a outra |
> | `similar`           | Esquerda           | As ideias se parecem                |
> | `opposes`           | Direita            | Esta nota contesta a outra          |
> | `missing`           | Direita            | Falta responder                     |
> | `leads to`          | Abaixo             | Consequência desta nota             |
> | `source`            | Acima              | Fonte usada nesta nota              |
> | `Previous` e `Next` | Esquerda e direita | Sequência                           |
>
> Atenção ao sentido: em `Challenger`, a outra nota contesta **esta**; em `opposes`, **esta** contesta a outra.

## Como começar

1. Instale e ative o K-Plex nos plugins da comunidade.
2. Rode **K-Plex: Open canvas** na paleta de comandos (`Ctrl+P`).
3. Clique em uma nota do gráfico para levá-la ao centro.
4. Para criar uma ligação, rode **Add relationship**, escolha a nota **na lista** e o campo.

> [!example]- Ajustes que deixam o gráfico mais limpo
>
> - Clique com o botão direito em uma área vazia e abra **Visibility**.
> - Desligue **Siblings**, **Web links** e **Images**. Deixe **Inferred** ligado, porque é ele que mostra os links comuns.
> - Em **Visual styling → Labels**, escreva `title, aliases` em **Name fields**, para ver o título em vez do nome do arquivo.

> [!warning] Cuidados
>
> - O plugin é novo. O próprio autor recomenda testar em poucas notas e manter um **backup**.
> - Criar uma ligação pelo gráfico **altera a nota**. E um nome que não existe pode virar uma nota nova.
> - Comece com um ou dois tipos de ligação. Com muitos, é fácil parar de preencher.

## Pratique

- [ ] Escolha uma nota sua que defenda uma ideia.
- [ ] Ligue a ela um contraponto, com `Challenger`.
- [ ] Ligue um apoio, com `Friend`.
- [ ] Veja o gráfico: que lado ficou vazio?

## Conexões

- [[Bussola de ideias|Bússola de ideias]], o conceito
- [[Plugins do Obsidian]]
- [[Zettelkasten|O método Zettelkasten]]

## Referências

- [K-Plex no GitHub](https://github.com/zsviczian/kplex) (em inglês)
- [Vault de ajuda do K-Plex](https://github.com/zsviczian/kplex-help), com exemplos (em inglês)
