---
title: 👨‍🏫 Professor Jocilé
description: "Quem escreve este site: os cursos que faço, os meus interesses fora da tecnologia e os meus contatos."
aliases:
  - Sobre
  - Sobre o autor
tags:
  - sobre
  - carreira
---

![[assets/images/annotated_aula.svg]]

> [!abstract] Olá 👋
> Sou **instrutor de TI no Senac Ceará** e desenvolvedor de sistemas. Minha experiência, meus projetos e o que uso no trabalho estão no currículo.
>
> 📄 **[[curriculo|Currículo]]** · **[[curriculo-en|CV in English]]** · 🏫 [[turmas/index|Minhas turmas]] · 📧 [contato@jocile.com](mailto:contato@jocile.com)

## Meus cursos

Agora estudo para ser [[Engenheiro de Agentes de IA|engenheiro de agentes de IA]]. Os cursos pausados estão adiados por um tempo, para eu terminar um de cada vez.

```base
filters:
  and:
    - file.inFolder("Formacao")
    - status
formulas:
  Curso: link(file, title)
  Escola: if(link.toString().contains("devsuperior"), "DevSuperior", if(link.toString().contains("asimov"), "Asimov", if(link.toString().contains("dio.me"), "DIO", if(link.toString().contains("senac"), "Senac", if(link.toString().contains("uninta"), "UNINTA", if(link.toString().contains("centec"), "Centec", "UVA"))))))
  Progresso: if(note["aulas-total"], html("<progress value='" + note["aulas-feitas"] + "' max='" + note["aulas-total"] + "'></progress> " + note["aulas-feitas"] + " de " + note["aulas-total"]), "")
  Percentual: if(note["aulas-total"], note["aulas-feitas"] / note["aulas-total"], 0)
  Horas: note["horas-aula"].toString().split(":")[0] + "h"
  Conclusão: if(finished, date(finished).format("YYYY"), "")
views:
  - type: table
    name: Em andamento
    filters:
      and:
        - status.contains("progresso")
    order:
      - formula.Curso
      - formula.Progresso
      - formula.Escola
      - formula.Horas
    sort:
      - property: formula.Percentual
        direction: DESC
  - type: table
    name: Concluídos
    filters:
      and:
        - status.contains("Concluído")
    order:
      - formula.Curso
      - formula.Conclusão
      - formula.Escola
      - formula.Horas
    sort:
      - property: finished
        direction: DESC
  - type: table
    name: Pausados e encerrados
    filters:
      or:
        - status.contains("Pausado")
        - status.contains("Encerrado")
    order:
      - formula.Curso
      - formula.Progresso
      - formula.Escola
      - formula.Horas
    sort:
      - property: formula.Percentual
        direction: DESC
```

Ver também: [[Formacao/|formações por área]]

> [!note]- Fora da tecnologia
> Dedico-me ao estudo da [[Introdução bíblica|Bíblia]] e da [[Teologia/|teologia]], à família e a estudos na área do [direito](https://flucianofeijao.com.br/novo/paginas-de-cursos/direito/). Pronomes: ele/dele.

> [!note]- Sites antigos
> - [Arquivos de aulas dos cursos técnicos em Redes de Computadores e Informática](https://sites.google.com/site/redesmediotec/home)
> - [Notas da Computação](https://programandopc.blogspot.com/), blog sobre Ciência da Computação
> - [Antigo site de notas de aulas](https://jocile.github.io/aulas/)
> - [Projetos antigos](https://jocile.github.io/site/projetos/)

## Fale comigo

📧 [E-mail](mailto:contato@jocile.com) · [LinkedIn](https://www.linkedin.com/in/jocileserra/) · [GitHub](https://github.com/jocile) · [Instagram](https://www.instagram.com/jocileserra) · [YouTube](https://www.youtube.com/channel/UC4YYb0PmbcHJJgEX-fkoutg) · [X](https://twitter.com/jocileserra)
