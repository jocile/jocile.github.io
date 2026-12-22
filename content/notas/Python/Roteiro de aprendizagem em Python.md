---
title: "Roteiro de aprendizagem em Python"
date: 2026-09-23
draft: false
tags:
  - python
  - roteiro
  - estudos
description: "Mapa de estudos para Python: do básico ao avançado, passando por POO, algoritmos, frameworks e automação."
---

# Roteiro de aprendizagem em Python

## Mapa do percurso

O percurso tem oito etapas, e cada uma prepara a seguinte: começa na sintaxe básica e termina nos testes.

```mermaid
flowchart TD
    accTitle: Roteiro de aprendizagem em Python
    accDescr: Oito etapas em sequência, do básico aos testes
    E1["`**1. Básico**<br>Sintaxe, variáveis, condicionais, funções e estruturas de dados`"]
    E2["`**2. POO**<br>Classes, herança e métodos`"]
    E3["`**3. Dados e algoritmos**<br>Pilhas, filas, árvores, recursão e ordenação`"]
    E4["`**4. Pacotes**<br>PyPI, pip e Conda`"]
    E5["`**5. Avançado**<br>Geradores, decoradores, iteradores e regex`"]
    E6["`**6. Frameworks web**<br>Django, Flask, FastAPI e Tornado`"]
    E7["`**7. Automação**<br>Arquivos, web scraping, interface gráfica e redes`"]
    E8["`**8. Testes**<br>Unitários, de integração, de ponta a ponta e TDD`"]
    E1 --> E2 --> E3 --> E4 --> E5 --> E6 --> E7 --> E8
    classDef base fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    classDef meio fill:#f6ead2,stroke:#a8742a,color:#3d2a0c,stroke-width:2px
    classDef pratica fill:#dcefdc,stroke:#3d7a45,color:#14331a,stroke-width:2px
    class E1,E2,E3 base
    class E4,E5 meio
    class E6,E7,E8 pratica
```

As cores separam os **fundamentos** (azul), o **aprofundamento** (amarelo) e a **aplicação** (verde).

## Por onde focar

- **Iniciante:** sintaxe, variáveis, listas, dicionários e condicionais
- **Intermediário:** POO, estruturas de dados e testes com unittest ou pytest
- **Avançado:** Django ou Flask, publicação na nuvem e arquivos csv e txt

## Conteúdo de cada etapa

> [!summary]- Etapa 1: Básico
> - Sintaxe básica
> - Variáveis
> - Tipos de dados
> - Condicionais
> - Conversão de tipos
> - Exceções
> - Funções
> - Listas, Tuplas, Conjuntos e Dicionários

> [!summary]- Etapa 2: POO
> - Classes
> - Herança
> - Métodos (incluindo métodos mágicos)

> [!summary]- Etapa 3: Estruturas de dados e algoritmos
> - Arrays e Listas Ligadas
> - Pilhas, Filas, Heaps
> - Tabelas Hash
> - Árvores de Busca Binária
> - Recursão
> - Algoritmos de Ordenação

> [!summary]- Etapa 4: Gerenciadores de Pacotes
> - PyPI
> - pip
> - Conda

> [!summary]- Etapa 5: Avançado
> - List Comprehensions
> - Geradores
> - Expressões
> - Paradigmas
> - Regex
> - Decoradores
> - Iteradores

> [!summary]- Etapa 6: Frameworks Web
> - Django
> - Flask
> - FastAPI
> - Tornado

> [!summary]- Etapa 7: Automação
> - Manipulação de arquivos
> - Web scraping
> - Automação de interface gráfica (GUI)
> - Automação de redes

> [!summary]- Etapa 8: Testes
> - Testes Unitários
> - Testes de Integração
> - Testes de ponta a ponta
> - Desenvolvimento guiado por testes (TDD)
