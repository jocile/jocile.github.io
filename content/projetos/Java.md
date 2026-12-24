---
title: ☕ Java
description: Framework Spring, Hibernate, TDD, APIs REST e Android Studio
tags:
  - projetos
quantidade: 38
---

## Projetos com nota

```base
filters:
  and:
    - file.inFolder("projetos/Java")
    - file.hasTag("projetos/nota")
formulas:
  Projeto: link(file, title)
  Repositório: link(repositorio, "GitHub")
properties:
  note.description:
    displayName: Descrição
  note.tecnologias:
    displayName: Tecnologias
  note.atualizado:
    displayName: Última atualização
  note.turmas:
    displayName: Turmas
views:
  - type: table
    name: Tabela
    order:
      - formula.Projeto
      - description
      - tecnologias
      - atualizado
      - turmas
      - formula.Repositório
    sort:
      - property: atualizado
        direction: DESC
```

## ☕ Java (Spring Boot, JPA, POO e Android)

| **Link do Repositório**                                                                   | **Descrição**                                                                              | **Última Atualização**  |
| ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ----------------------- |
| [jocile/animal-poo](https://github.com/jocile/animal-poo)                                 | Atividade prática de criação de classes em Java.                                           | Consolidado (Histórico) |
| [jocile/bds01](https://github.com/jocile/bds01)                                           | Projeto inicial prático simulando desenvolvimento orientado a testes (Forked).             | Histórico Antigo        |
| [jocile/bds02](https://github.com/jocile/bds02)                                           | Desafio guiado por Test Driven Development (TDD) no ecossistema Devsuperior (Forked).      | Histórico Antigo        |
| [jocile/bds03](https://github.com/jocile/bds03)                                           | Desafio de validação e segurança no bootcamp @devsuperior (Forked).                        | 14 de Set de 2022       |
| [jocile/bds04](https://github.com/jocile/bds04)                                           | Desafio bootcamp Spring-React do curso @devsuperior (Forked).                              | Consolidado (Histórico) |
| [jocile/bds05](https://github.com/jocile/bds05)                                           | Desafio movieflix cap 4 bootcamp @devsuperior (Forked).                                    | Consolidado (Histórico) |
| [jocile/cadastro07](https://github.com/jocile/cadastro07)                                 | Exercicios com java                                                                        | 23 de Jun de 2023       |
| [jocile/bds08](https://github.com/jocile/bds08)                                           | Desafio no Bootcamp @devsuperior com Spring-boot e ReactJS com gráficos de rosca (Forked). | 25 de Mar de 2024       |
| [jocile/bds10](https://github.com/jocile/bds10)                                           | Desafio TDD do bootcamp de React @devsuperior (Forked).                                    | 17 de Mar de 2024       |
| [jocile/cadastro](https://github.com/jocile/cadastro)                                     | Sistema de cadastro desenvolvido com Java.                                                 | Consolidado (Histórico) |
| [jocile/cadastrodefuncionarios](https://github.com/jocile/cadastrodefuncionarios)         | Exercícios em sala de aula de programação com Java                                         | 28 de Jun de 2023       |
| [jocile/cadastro-de-alunos](https://github.com/jocile/cadastro-de-alunos)                 | Exercício de desenvolvimento de sistemas de cadastro para o Senac.                         | Consolidado (Histórico) |
| [jocile/catalog](https://github.com/jocile/catalog)                                       | Product catalog app developed at @devsuperior bootcamp.                                    | Consolidado (Histórico) |
| [jocile/catalogo](https://github.com/jocile/catalogo)                                     | Exercicios com java                                                                        | 23 de Jun de 2023       |
| [jocile/carteiradeclientes](https://github.com/jocile/carteiradeclientes)                 | App nativo Android para cadastro e gestão de carteira de clientes.                         | 19 de Jul de 2020       |
| [jocile/conta-poo](https://github.com/jocile/conta-poo)                                   | Algoritmos em Java usando conceitos de POO aplicados nas aulas.                            | Consolidado (Histórico) |
| [jocile/dscatalog](https://github.com/jocile/dscatalog)                                   | Catálogo de produtos com Spring Boot e React desenvolvido no bootcamp @devsuperior.        | 28 de Jan de 2024       |
| [jocile/dscatalog-old](https://github.com/jocile/dscatalog-old)                           | Versão antiga do repositório dscatalog (substituído pelo repositório catalog).             | Histórico Antigo        |
| [jocile/dsclient](https://github.com/jocile/dsclient)                                     | Projeto de gerenciamento de clientes criado no bootcamp da @devsuperior.                   | Histórico Antigo        |
| [jocile/dsmeta](https://github.com/jocile/dsmeta)                                         | Sistema de consulta de relatórios de vendas e notificações via SMS (@devsuperior).         | Histórico Antigo        |
| [jocile/dsmovie](https://github.com/jocile/dsmovie)                                       | Projeto de catálogo e avaliação de filmes criado com a stack Spring e React.               | Histórico Antigo        |
| [jocile/dsvendas-old](https://github.com/jocile/dsvendas-old)                             | Projeto legado em Spring e React com foco em dashboards comerciais.                        | 08 de Nov de 2021       |
| [jocile/eventoapp](https://github.com/jocile/eventoapp)                                   | Aplicação web em Spring Boot usada como exemplo de arquitetura MVC em sala de aula.        | 20 de Mai de 2020       |
| [jocile/example](https://github.com/jocile/example)                                       | Repositório contendo exercícios básicos e algoritmos diversos escritos em Java.            | Histórico Antigo        |
| [jocile/jpabook](https://github.com/jocile/jpabook)                                       | Exemplo de mapeamento JPA para uso didático em aulas.                                      | Consolidado (Histórico) |
| [jocile/jpa-hibernate](https://github.com/jocile/jpa-hibernate)                           | Código de acompanhamento do Aulão de Introdução a JPA, Hibernate e MySQL (Forked).         | Histórico Antigo        |
| [jocile/lab-padroes-projeto-spring](https://github.com/jocile/lab-padroes-projeto-spring) | Exemplos práticos de uso dos Padrões de Projeto dentro do ecossistema Spring (Forked).     | Histórico Antigo        |
| [jocile/movieflix](https://github.com/jocile/movieflix)                                   | Desafio do Bootcamp SpringBoot @devsuperior: catálogo/avaliação de filmes (Forked).        | 03 de Mar de 2024       |
| [jocile/patterns](https://github.com/jocile/patterns)                                     | Implementação e exemplos práticos de Padrões de Projeto (Design Patterns).                 | 24 de Ago de 2022       |
| [jocile/personapi](https://github.com/jocile/personapi)                                   | API REST com Spring Boot para cadastro e gerenciamento de pessoas de uma organização.      | Histórico Antigo        |
| [jocile/programador-senac](https://github.com/jocile/programador-senac)                   | Algoritmos em Java usados como exemplos didáticos nas aulas.                               | Consolidado (Histórico) |
| [jocile/projetoWD](https://github.com/jocile/projetoWD)                                   | Estudo de Spring Boot com os amigos.                                                       | 18 de Out de 2021       |
| [jocile/sales-dashboard](https://github.com/jocile/sales-dashboard)                       | Dashboard web de análise de performance de vendas em Spring e React (Forked).              | Histórico Antigo        |
| [jocile/test](https://github.com/jocile/test)                                             | Projetos de testes e estudos guiados por Test Driven Development (TDD).                    | Histórico Antigo        |
| [jocile/virtualpet](https://github.com/jocile/virtualpet)                                 | Aplicativo de jogo virtual de animais com Java e POO.                                      | Consolidado (Histórico) |
| [jocile/bancodigital](https://github.com/jocile/bancodigital)                             | Exercicios em sala de aula                                                                 | 19 de Ago de 2022       |
| [jocile/desafio-poo-dio](https://github.com/jocile/desafio-poo-dio)                       | Desafio de código                                                                          | 25 de Mar de 2022       |

