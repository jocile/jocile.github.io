---
title: Sistema Johnny.Decimal
description: "Um endereço numérico para cada pasta, para achar arquivos sem procurar."
date: '2026-08-18'
draft: false
tags:
  - metodo
  - metodo/organizacao
aliases:
  - notas/obsidian/sistema-johnny.decimal
Parent: "[[Metodologias de organizacao]]"
Friend: "[[Metodo PARA]]"
Challenger: "[[Zettelkasten]]"
---

> [!abstract] Resumo
> O **Johnny.Decimal** dá um número a cada pasta, como o endereço de uma casa. Você escolhe a área e a categoria, entre **no máximo dez** opções de cada vez, e chega ao arquivo.

## Veja funcionando

Onde está o recibo do imposto de renda de 2023?

```mermaid
flowchart TD
    A["ÁREA<br>10-19 Finanças"] --> B["CATEGORIA<br>11 Impostos"]
    B --> C["ID<br>11.01 Imposto de renda 2023"]
    C --> D["recibo.pdf"]
```

O endereço é `11.01`. Ele vale no computador, na nuvem e até na etiqueta de uma pasta de papel.

## As três partes

| Parte | Exemplo | O que é |
| --- | --- | --- |
| **Área** | `10-19 Finanças` | Um grande assunto da sua vida ou do trabalho |
| **Categoria** | `11 Impostos` | Um grupo de coisas parecidas |
| **ID** | `11.01 Imposto de renda 2023` | A pasta onde os arquivos ficam |

> [!info] As regras
>
> 1. **Até dez** áreas, e até dez categorias em cada uma.
> 2. O **número vem antes** do nome. Assim, a ordem é a mesma em qualquer aparelho.
> 3. O **ponto** separa a categoria do item.
> 4. Um **índice** lista todos os números. É nele que você procura quando esquece.

> [!warning] Quando não usar
>
> - **Poucos arquivos:** a busca do computador resolve sem número nenhum.
> - **Pastas usadas por programas:** renumerar muda o caminho e pode quebrar links e scripts.
> - **Ideias:** uma ideia pertence a vários assuntos, e o endereço é um só.

## Pratique

- [ ] Liste os grandes assuntos dos seus arquivos, no máximo dez.
- [ ] Escolha **um** e divida-o em categorias. Prefira poucas e amplas.
- [ ] Numere só essa área e use-a por um mês antes de numerar o resto.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **tudo o que você guarda precisa de um endereço só.**

- ⬆️ **De onde vem:** [[Metodologias de organizacao|Metodologias de organização]], que mostra o problema que ele resolve
- ⬅️ **Parecido:** [[Metodo PARA|PARA]], que também começa por poucas pastas, mas separa pelo uso
- ➡️ **Contesta:** [[Zettelkasten]], em que a mesma ideia se alcança por vários caminhos

## Referências

- Johnny.Decimal: [introdução](https://johnnydecimal.com/10-19-concepts/11-core/11.01-introduction/) e [áreas e categorias](https://johnnydecimal.com/documentation/areas-and-categories), do site oficial (em inglês)
