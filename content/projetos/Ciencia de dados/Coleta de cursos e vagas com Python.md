---
title: Coleta de cursos e vagas com Python
date: 2026-12-29
draft: false
tags:
  - projetos/nota
  - python
tecnologias: Python, Selenium
atualizado: 2026-12-28
repositorio: https://github.com/jocile/cursos-senacce
turmas:
  - "[[turmas/programador de sistema/index|Programador de Sistemas (sugerido)]]"
description: Scripts em Python que reúnem cursos e vagas de emprego do Senac em Sobral num relatório, com um exercício de testes para a aula.
Parent: "[[Arquivos csv com Python]]"
Friend: "[[Testes com mock]]"
Child: "[[cursos_senac_sobral]]"
---

> [!abstract] O projeto
> Cursos e vagas do Senac em Sobral ficam em sites diferentes, com uma página para cada item. Estes scripts juntam datas, horários, preços e requisitos num relatório só. Código em [jocile/cursos-senacce](https://github.com/jocile/cursos-senacce).

A página [[cursos_senac_sobral|Cursos do Senac em Sobral]] nasceu deste projeto. Hoje ela é gerada por uma versão mais nova, com Beautiful Soup.

## Como executar

É preciso ter Python 3.10 ou mais novo, Google Chrome e internet. Testado com Python 3.12 no Windows:

```powershell
git clone https://github.com/jocile/cursos-senacce.git
cd cursos-senacce
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py --csv
.\.venv\Scripts\python.exe app_vagas.py --csv
.\.venv\Scripts\python.exe app_psg.py --csv
```

O primeiro comando de coleta gera os cursos pagos; o segundo, as vagas de emprego; o terceiro, as bolsas do Programa Senac de Gratuidade (PSG). Com `--visivel`, a janela do Chrome aparece durante a coleta.

## Como funciona

```mermaid
flowchart TD
    A[Abre a lista no site] --> B[Visita a página de cada item]
    B --> C{A página respondeu?}
    C -- sim --> D[Lê o texto e separa preço, datas e idade]
    C -- não --> E[Avisa e anota o que faltou]
    D --> F[Relatório em Markdown e planilha CSV]
    E --> F
```

## Tecnologias e decisões

- **Selenium**, porque os detalhes ficam em abas que só mostram o texto depois do clique.
- **Uma falha não derruba a coleta:** a página que não responde entra numa lista no fim.
- **O texto original fica guardado:** se o site mudar o formato, a coluna extraída sai vazia, mas nada se perde.

> [!warning] Site muda sem avisar
> A coleta depende da estrutura das páginas. Confirme valores e prazos na página oficial.

## Use em aula

**Turma:** [[turmas/programador de sistema/index|Programador de Sistemas]], UC3, depois da aula [[uc3.02 - testes automatizados com pytest]]. Tempo estimado: 1h.

- [ ] Escreva testes para `parsear_preco` e `parsear_periodo` (`app.py`) e `data_iso` (`comum.py`). Nenhuma delas abre o navegador. **Pronto quando** 5 testes passam: preço com desconto, sem desconto, texto sem preço, período com dias da semana e data que não existe, como `31/02/2026`.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **separe o que lê o site do que interpreta o texto, para testar sem internet.**

- ⬆️ **De onde vem:** [[Arquivos csv com Python]], o formato em que a coleta é gravada
- ⬅️ **Apoia:** [[Testes com mock]], que troca o site por um dublê durante o teste
- ⬇️ **Leva a:** [[cursos_senac_sobral|Cursos do Senac em Sobral]], a página que nasceu desta coleta

## Origem e créditos

Projeto próprio. Os textos dos cursos e das vagas são do [Senac Ceará](https://www.ce.senac.br/).
