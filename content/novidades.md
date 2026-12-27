---
title: ✨ Novidades
description: Notas e aulas mais recentes do site, por área
date: 2026-12-27
draft: false
quartz-properties: false
enableToc: false
cssclasses:
  - trilha
  - novidades
---

> [!topo] O que há de novo *nas notas e nas aulas*
> As 40 mais recentes de cada área, por mês. O selo **nova** marca as dos últimos 7 dias; **revisada**, uma nota antiga que mudou de conteúdo.

```base
filters:
  and:
    - or:
        - file.inFolder("notas")
        - file.inFolder("turmas")
        - file.inFolder("projetos")
        - file.inFolder("teologia")
    - file.name != "index"
    - draft != true
    - date || updated
    - formula.Quando <= today()
formulas:
  Revisada: if(updated, if(date, date(updated) > date(date), true), false)
  Quando: if(formula.Revisada, date(updated), date(date))
  Mes: formula.Quando.format("YYYY/MM · MMMM")
  Data: formula.Quando.format("DD/MM")
  Nota: link(file, title)
  Selo: if(formula.Revisada, "revisada", if(formula.Quando > today() - "7d", "nova", ""))
views:
  - type: table
    name: Tudo
    limit: 40
    groupBy:
      property: formula.Mes
      direction: DESC
    order:
      - formula.Data
      - formula.Nota
      - formula.Selo
    sort:
      - property: formula.Quando
        direction: DESC
  - type: table
    name: Aulas
    limit: 40
    filters:
      and:
        - file.inFolder("turmas")
    groupBy:
      property: formula.Mes
      direction: DESC
    order:
      - formula.Data
      - formula.Nota
      - formula.Selo
    sort:
      - property: formula.Quando
        direction: DESC
  - type: table
    name: Notas técnicas
    limit: 40
    filters:
      and:
        - file.inFolder("notas")
    groupBy:
      property: formula.Mes
      direction: DESC
    order:
      - formula.Data
      - formula.Nota
      - formula.Selo
    sort:
      - property: formula.Quando
        direction: DESC
  - type: table
    name: Python
    limit: 40
    filters:
      and:
        - file.inFolder("notas")
        - file.hasTag("python")
    groupBy:
      property: formula.Mes
      direction: DESC
    order:
      - formula.Data
      - formula.Nota
      - formula.Selo
    sort:
      - property: formula.Quando
        direction: DESC
  - type: table
    name: IA
    limit: 40
    filters:
      and:
        - file.inFolder("notas")
        - file.hasTag("inteligencia-artificial")
    groupBy:
      property: formula.Mes
      direction: DESC
    order:
      - formula.Data
      - formula.Nota
      - formula.Selo
    sort:
      - property: formula.Quando
        direction: DESC
  - type: table
    name: Teologia
    limit: 40
    filters:
      and:
        - file.inFolder("teologia")
    groupBy:
      property: formula.Mes
      direction: DESC
    order:
      - formula.Data
      - formula.Nota
      - formula.Selo
    sort:
      - property: formula.Quando
        direction: DESC
  - type: table
    name: Projetos
    limit: 40
    filters:
      and:
        - file.inFolder("projetos")
    groupBy:
      property: formula.Mes
      direction: DESC
    order:
      - formula.Data
      - formula.Nota
      - formula.Selo
    sort:
      - property: formula.Quando
        direction: DESC
```
