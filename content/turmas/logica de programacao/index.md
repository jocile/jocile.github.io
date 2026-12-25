---
quartz-properties: false
title: ✨ Lógica de programação
description: Criando algoritmos estruturados em programação
tags:
  - turma
  - logica/aulas
Carga-horária: 60 horas em 15 aulas
Período: 26/11/2026 a 18/12/2026
Horário: Segunda a Sexta das 08:00 às 11:30
Unidades-curriculares: 1
link: "[Senac PSG - Programador Web](https://psg.ce.senac.br/oportunidade/programador-web-2/)"
status: ✅ Concluído
horas-aula:
  - 60
cssclasses:
  - trilha
---

> [!topo] Do primeiro programa *ao mini-banco*
> 15 aulas · 60 horas · 26/11 a 18/12/2026
>
> **[[uc1.01 - Introducao a logica e algoritmos|Começar pela aula 1]]**

## Aulas

```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - uc == 1
    - draft != true
formulas:
  Bloco: if(aula <= 4, "01 Primeiros programas", if(aula <= 7, "02 Repetir e organizar", if(aula <= 12, "03 Funções e o mini-banco", "04 Testar e entregar")))
  Tema: link(file, title.replace(/^uc[\d.]+ - /, ""))
  Data: note.date.format("DD/MM")
properties:
  note.aula:
    displayName: Aula
views:
  - type: table
    name: Aulas
    groupBy:
      property: formula.Bloco
      direction: ASC
    order:
      - aula
      - formula.Tema
      - formula.Data
    sort:
      - property: aula
        direction: ASC
    columnSize:
      formula.Tema: 480
```

> [!success] 🖥️ Habilidades
> 1. Resolver problemas lógicos e aritméticos.
> 2. Construir expressões lógicas e aritméticas.
> 3. Interpretar textos técnicos.

> [!success] 🖥️ Conhecimentos
> - Lógica de programação: conceitos.
> - Algoritmo: tipos primitivos, constantes, variáveis, expressões aritméticas, expressões lógicas, comando de atribuição, comandos de entrada e saída, utilização de variáveis literais, operadores e expressões literais.
> - Estruturas de controle: estrutura sequencial, estruturas de seleção, estruturas de repetição, encadeamento de estruturas condicionais, criação de códigos com tomada de decisão, laços infinitos, contadores, looping infinito, contadores finitos, execução de ordem crescente ou decrescente, criação e manipulação de vetores com comandos de repetição.
> - Vetor e matriz: ordenação de vetores, métodos de pesquisa (binário e sequencial), conceito e manipulação de matriz, conceito de registro, gravação de informações em registro, utilização de arquivos indexados, manipulação de tabelas.
> - Testes: conceito de testes de mesa, “debugadores” e sua evolução nas várias linguagens, técnicas de identificação de erros, a importância da qualidade do código programado.
> - Paradigmas de programação: programação estruturada, modularização de sistemas, funções e seu retorno, utilização de procedimentos, parâmetros, conceito de programação OO.

[[cursos_senac_sobral#Cursos gratuitos (PSG)|Cursos gratuitos do Senac em Sobral]] 
