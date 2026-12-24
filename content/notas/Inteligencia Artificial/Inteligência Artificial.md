---
title: "Inteligência Artificial"
description: "Estudos em Inteligência Artificial"
tags:
- Inteligencia-artificial
---

```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - file.ext == "md"
    - file.path != this.file.path
    - file.name != "index"
    - draft != true
formulas:
  Página: link(file, if(title, title, file.name))
  Data: file.mtime.format("DD/MM/YY")
properties:
  note.description:
    displayName: Descrição
views:
  - type: table
    name: Páginas
    order:
      - formula.Página
      - description
      - formula.Data
    sort:
      - property: file.mtime
        direction: DESC
```
