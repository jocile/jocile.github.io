---
title: 🔭 Jocilé 👨‍🏫
description: Site de anotações sobre estudos do professor Jocilé
quartz-properties: false
enableToc: false
showReadingTime: false
showComma: false
cssclasses:
- entrada
- retrato
- cards
- cards-cols-3
---

> [!topo] Ensino programação *e crio apps personalizados*
> Olá 👋 Sou o [[professor_Jocile|professor Jocilé]], do [Senac Ceará](https://www.fecomercio-ce.com.br/senacce/). Aqui ficam as minhas aulas, notas e projetos.
>
> 📧 [contato@jocile.com](mailto:contato@jocile.com) · 📄 [[curriculo|Currículo]]
>
> ![[avatar.jpeg|Foto do professor Jocilé|150]]

## Por onde começar

| Você é | O que encontra | Comece aqui |
| --- | --- | --- |
| 👨‍💻 Aluno | Aulas, exercícios e soluções | [[turmas/logica de programacao/index\|Turma mais recente: Lógica de programação]] |
| 💼 Dono de negócio | App personalizado para gerir por resultados | [[servicos/index\|Veja o serviço e peça um orçamento]] |
| 🔎 Curioso por tecnologia | Python, IA, web e redes, com exemplos | [[notas/index\|Notas sobre tecnologia]] |

> [!tip] 🗓 Próximas turmas no Senac em Sobral
> [[cursos_senac_sobral#Cursos gratuitos (PSG)|Cursos gratuitos (PSG)]] · [[cursos_senac_sobral#Cursos pagos|Cursos pagos]]

## Para o seu negócio

| Serviço | O que resolve | Veja |
| --- | --- | --- |
| 📱 App personalizado | Vitrine, pedidos e painel de resultados num serviço só | [[servicos/index\|Veja as três partes]] |
| 📝 Exemplos de proposta | Um por tipo de negócio, com as telas | [[servicos/index#Exemplos de proposta\|Veja os exemplos]] |
| 💬 Tem dúvida? | Conte o que mais dá trabalho hoje | [Fale comigo](mailto:contato@jocile.com) |

## Explore

| Assunto | O que tem |
| --- | --- |
| [[turmas/index\|🧑‍💼 Turmas]] | Aulas por curso |
| [[projetos/index\|🗃 Projetos]] | Código e materiais |
| [[Formacao/index\|🎓 Formação]] | O que estudei e estudo |
| [[teologia/index\|📖 Teologia]] | Estudos bíblicos |
| [[vagas/index\|📌 Vagas]] | Oportunidades de trabalho |
| [🌐 Tópicos](/tags/) | Tudo por assunto |

## Novidades

> [!novidades] Novidades
>
> > [!area] 🧑‍💼 Aulas
> > ```base
> > filters:
> >   and:
> >     - file.inFolder("turmas")
> >     - file.name != "index"
> >     - draft != true
> >     - date || updated
> >     - formula.Quando <= today()
> > formulas:
> >   Revisada: if(updated, if(date, date(updated) > date(date), true), false)
> >   Quando: if(formula.Revisada, date(updated), date(date))
> >   Data: formula.Quando.format("DD/MM")
> >   Nota: link(file, title)
> >   Selo: if(formula.Revisada, "revisada", if(formula.Quando > today() - "7d", "nova", ""))
> > views:
> >   - type: table
> >     name: Aulas
> >     limit: 3
> >     order:
> >       - formula.Data
> >       - formula.Nota
> >       - formula.Selo
> >     sort:
> >       - property: formula.Quando
> >         direction: DESC
> > ```
>
> > [!area] 💻 Notas técnicas
> > ```base
> > filters:
> >   and:
> >     - file.inFolder("notas")
> >     - file.name != "index"
> >     - draft != true
> >     - date || updated
> >     - formula.Quando <= today()
> > formulas:
> >   Revisada: if(updated, if(date, date(updated) > date(date), true), false)
> >   Quando: if(formula.Revisada, date(updated), date(date))
> >   Data: formula.Quando.format("DD/MM")
> >   Nota: link(file, title)
> >   Selo: if(formula.Revisada, "revisada", if(formula.Quando > today() - "7d", "nova", ""))
> > views:
> >   - type: table
> >     name: Notas técnicas
> >     limit: 3
> >     order:
> >       - formula.Data
> >       - formula.Nota
> >       - formula.Selo
> >     sort:
> >       - property: formula.Quando
> >         direction: DESC
> > ```
>
> > [!area] 📖 Teologia
> > ```base
> > filters:
> >   and:
> >     - file.inFolder("teologia")
> >     - file.name != "index"
> >     - draft != true
> >     - date || updated
> >     - formula.Quando <= today()
> > formulas:
> >   Revisada: if(updated, if(date, date(updated) > date(date), true), false)
> >   Quando: if(formula.Revisada, date(updated), date(date))
> >   Data: formula.Quando.format("DD/MM")
> >   Nota: link(file, title)
> >   Selo: if(formula.Revisada, "revisada", if(formula.Quando > today() - "7d", "nova", ""))
> > views:
> >   - type: table
> >     name: Teologia
> >     limit: 3
> >     order:
> >       - formula.Data
> >       - formula.Nota
> >       - formula.Selo
> >     sort:
> >       - property: formula.Quando
> >         direction: DESC
> > ```

[[novidades|Ver todas as novidades]]
