---
title: 💻 Ciência de Dados
description: Python, Scripts de automação, IA (Docling/Ollama), Pandas, Streamlit e ML
tags:
  - projetos
quantidade: 19
---

## Projetos com nota

```base
filters:
  and:
    - file.inFolder("projetos/Ciencia de dados")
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

## 🐍 Python / Jupyter Notebook / Ciência de Dados

| **Link do Repositório**                                                                                 | **Descrição**                                                                                            | **Última Atualização** |
| ------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------- |
| [jocile/Algebra-Linear-com-Python](https://github.com/jocile/Algebra-Linear-com-Python)                 | Aplicações práticas de tópicos de Álgebra Linear utilizando Python no Jupyter (Forked).                  | 23 de Fev de 2021      |
| [jocile/Aulas-de-python](https://github.com/jocile/Aulas-de-python)                                     | Repositório contendo exercícios e scripts das aulas de Python.                                           | 18 de Nov de 2024      |
| [jocile/Banco-de-dados-com-python](https://github.com/jocile/Banco-de-dados-com-python)                 | Exemplos de acesso e integração de bancos de dados com Python (Forked).                                  | 28 de Set de 2022      |
| [jocile/Dashboard-Streamlit-Pandas-Plotly](https://github.com/jocile/Dashboard-Streamlit-Pandas-Plotly) | Dashboard interativo construído em Python utilizando Streamlit, Pandas e Plotly.                         | Recente / Ativo        |
| [jocile/django-os-primeiros-passos](https://github.com/jocile/django-os-primeiros-passos)               | Experimentos iniciais e rotas usando o framework Django (Forked).                                        | 04 de Set de 2018      |
| [jocile/djangotutorial](https://github.com/jocile/djangotutorial)                                       | Repositório de acompanhamento do tutorial oficial do Django.                                             | 05 de Dez de 2024      |
| [jocile/Docling-gpu-ollama](https://github.com/jocile/Docling-gpu-ollama)                               | Script em Python desenvolvido para processar e converter documentos PDF utilizando a biblioteca Docling. | Recente / Ativo        |
| [jocile/exemplos-de-python](https://github.com/jocile/exemplos-de-python)                               | Exemplos de programação com Python (Forked).                                                             | 31 de Mai de 2024      |
| [jocile/flask-colab](https://github.com/jocile/flask-colab)                                             | Criando uma api no Colab com flask.                                                                      | 27 de Jun de 2024      |
| [jocile/image-processing-package](https://github.com/jocile/image-processing-package)                   | Exercício prático focado na criação de pacotes de processamento de imagem em Python (Forked).            | 30 de Mai de 2025      |
| [jocile/meus](https://github.com/jocile/meus)                                                           | Testes de exercícios em sala de aula (Forked).                                                           | 28 de Mai de 2024      |
| [jocile/Minha-Biblioteca-Tkinter](https://github.com/jocile/Minha-Biblioteca-Tkinter)                   | Exemplo simples de interface gráfica Desktop construída em Python (Forked).                              | 20 de Set de 2015      |
| [jocile/projeto-cadastro-de-alunos](https://github.com/jocile/projeto-cadastro-de-alunos)               | Projeto integrador da equipe de programador de sistemas do curso do Senac.                               | 11 de Jul de 2024      |
| [jocile/projeto-conta-bancaria](https://github.com/jocile/projeto-conta-bancaria)                       | Projeto integrador da equipe de programador de sistemas do curso do Senac (Kivy).                        | 11 de Jul de 2024      |
| [jocile/reducao-de-dimensionalidade](https://github.com/jocile/reducao-de-dimensionalidade)             | Desafio de Projeto: Redução de Dimensionalidade em Imagens para Redes Neurais da DIO.me.                 | 25 de Jun de 2025      |
| [jocile/teste](https://github.com/jocile/teste)                                                         | Uso para meus arquivos da aula de python.                                                                | 17 de Out de 2024      |
| [jocile/TransferLearning](https://github.com/jocile/TransferLearning)                                   | Desafio de aplicar o método de Transfer Learning em uma rede de Deep Learning no Colab.                  | 23 de Mar de 2025      |
| [jocile/nutrilab](https://github.com/jocile/nutrilab)                                                   | Client management system for nutritionists                                                               | 09 de Jul de 2022      |
