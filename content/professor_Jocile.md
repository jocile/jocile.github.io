---
title: 👨‍🏫 Professor Jocilé
description: "Instrutor de TI e desenvolvedor de sistemas. Sobre o autor deste site: experiência, formação e projetos."
aliases:
  - Sobre
  - Sobre o autor
tags:
  - sobre
  - carreira
---

![[assets/images/annotated_aula.svg]]

> [!abstract] Olá 👋
> Sou **instrutor de TI no Senac Ceará** e desenvolvedor de sistemas. Ensino informática e programação desde 2018 e crio aplicativos e agentes de IA.
>
> 📄 **[[curriculo|Currículo]]** · **[[curriculo-en|CV in English]]** · 📧 [contato@jocile.com](mailto:contato@jocile.com)

## Onde ensinei

| Período | Onde | Disciplinas |
| --- | --- | --- |
| **11/2022 até hoje** | [Senac Ceará](https://www.fecomercio-ce.com.br/senacce/) | Programação, Python, Excel e informática ([[turmas/index\|ver turmas]]) |
| 08/2019 a 08/2023 | Centec, em escolas estaduais | Redes, Informática e Desenvolvimento de Sistemas |
| 10/2021 a 12/2021 | Senac Ceará (temporário) | Informática |
| 03/2018 a 12/2018 | Pronatec | Redes de Computadores |

## O que uso

| Área | Tecnologias |
| --- | --- |
| 🌐 **Web** | HTML, CSS, JavaScript, TypeScript, React, Next.js |
| ⚙️ **Back-end** | Python, Java, PHP, Node.js, SQL |
| 🤖 **IA e automação** | Claude Code, GitHub Copilot, n8n, Excel |
| 🖥️ **Infraestrutura** | Linux, Docker, Redes, Git |

> [!info]- Frameworks, ferramentas e métodos
> - **Frameworks:** Django e Flask (Python), Spring Boot (Java), Laravel (PHP), Express (Node.js)
> - **Bancos de dados:** SQL e MySQL
> - **IA:** engenharia de prompts, Claude Code, GitHub Copilot, Antigravity
> - **Redes:** Administração de Redes e Cisco (IT Essentials, Endpoint Security e CyberOps Associate)
> - **Escrita e publicação:** GitHub, Obsidian, Quartz
> - **Métodos:** Scrum e metodologias ativas de aprendizagem
> - **Estudos iniciados:** Power BI, Análise de Dados e Machine Learning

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

> [!note]- Formação acadêmica
> - [[Especializacao em Redes e Seguranca|Especialização em Redes de Computadores e Segurança de Sistemas]], [UNINTA](https://uninta.edu.br/site/pos-graduacao/), 2016 – 02/2022
> - [[Ciencias da Computacao|Bacharelado em Ciência da Computação]], [Universidade Estadual do Vale do Acaraú (UVA)](https://www.uva.ce.gov.br/cursos/cursos-graduacao/cg-computacao/), 2007 – 2013
> - [[Tecnico em Eletroeletronica|Técnico em Eletroeletrônica]], [Centec](https://www.centec.org.br/cursos-tecnicos-nivel-medio/), 2006 – 2008

> [!note]- About me (English)
> IT instructor and systems developer with a Bachelor's degree in Computer Science and a postgraduate specialization in Computer Networks and Systems Security. Has taught computing, logic and programming since 2018 and supervised professional internship classes in state vocational schools. Builds with React, Next.js, TypeScript, Java (Spring Boot), PHP (Laravel) and Python, and is studying AI agents.
>
> Full details in the [[curriculo-en|CV in English]].

> [!note]- Fora da tecnologia
> Dedico-me ao estudo da [[Introdução bíblica|Bíblia]] e da [[Teologia/|teologia]], à família e a estudos na área do [direito](https://flucianofeijao.com.br/novo/paginas-de-cursos/direito/). Pronomes: ele/dele.

> [!note]- Sites antigos
> - [Arquivos de aulas dos cursos técnicos em Redes de Computadores e Informática](https://sites.google.com/site/redesmediotec/home)
> - [Notas da Computação](https://programandopc.blogspot.com/), blog sobre Ciência da Computação
> - [Antigo site de notas de aulas](https://jocile.github.io/aulas/)
> - [Projetos antigos](https://jocile.github.io/site/projetos/)

## Fale comigo

📧 [E-mail](mailto:contato@jocile.com) · [LinkedIn](https://www.linkedin.com/in/jocileserra/) · [GitHub](https://github.com/jocile) · [Instagram](https://www.instagram.com/jocileserra) · [YouTube](https://www.youtube.com/channel/UC4YYb0PmbcHJJgEX-fkoutg) · [X](https://twitter.com/jocileserra)
