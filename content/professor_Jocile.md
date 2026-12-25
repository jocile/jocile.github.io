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

Agora estudo para ser [[Engenheiro de Agentes de IA|engenheiro de agentes de IA]]. Os cursos pausados estão adiados por um tempo, para eu terminar um de cada vez. A aba **Concluídos** mostra só formações completas; os cursos que terminei na Asimov estão logo abaixo dela. As horas são a carga informada por cada escola; na Asimov, contam só o vídeo, sem o tempo de prática.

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
  Horas: note["horas-aula"].toString().split(":")[0] + "h" + if(link.toString().contains("asimov"), " de vídeo", "")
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

> [!check]- Cursos concluídos na Asimov Academy
> Fazem parte das formações [[Engenheiro de Agentes de IA]], [[Analista de Dados]] e [[Formacao AI Designer|IA Designer]], ainda incompletas.
>
> **IA e agentes**
>
> - Fundamentos da IA Generativa
> - Por dentro das LLMs: como funcionam modelos como o ChatGPT?
> - [[engenharia de prompt|Engenharia de Prompts]]
> - Seus 3 Primeiros Agentes em 30 Minutos
> - Abrindo meu Setup Pessoal de Agentes no Claude
> - Criando agentes com GPT
> - Dominando o [[OpenClaw]]
> - Projeto: Jarvis, seu agente pessoal com Claude Code
>
> **Ferramentas de IA para desenvolver**
>
> - Claude Desktop
> - Masterclass [[ClaudeCode|Claude Code]]
> - Claude Avançado: Skills, Conectores, Artefatos e SubAgents
> - Dominando o Antigravity
> - Cursor 3: Desenvolvimento Assistido por IA
> - CursorAI: ganhe 10x mais produtividade com a IDE de IA
> - Masterclass Criando Interfaces Absurdas com IA
>
> **Automação**
>
> - Dominando Automações com [[n8n]]
> - N8N Open-Source: Use a ferramenta de forma gratuita
>
> **Programação**
>
> - Introdução à Lógica de Programação
> - Aprendendo Python: Conceitos Básicos
> - Criando seu Setup para Programação Python
> - Lendo e Escrevendo Arquivos
> - Git e GitHub: Controle de Versão e Colaboração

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
