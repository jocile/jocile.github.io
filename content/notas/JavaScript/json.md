---
title: "JSON: guardar e trocar dados em texto"
date: 2026-02-14
draft: false
tags:
  - javascript/json
  - python/arquivos
  - web
description: "O que é JSON, como salvar e ler dados com ele em Python e JavaScript e quais erros de sintaxe são mais comuns."
---

> [!abstract] Resumo
> O **JSON** transforma os dados do programa em texto. Com ele, salvamos o mini-banco em um arquivo e trocamos dados com outros programas, mesmo escritos em outra linguagem.

## O programa fecha e o saldo some

Uma variável só existe enquanto o programa roda. Para não perder a conta do cliente, vamos guardá-la em um arquivo:

```python
import json

conta = {"titular": "José", "saldo": 500.0, "ativa": True, "limite": None}

with open("conta.json", "w", encoding="utf-8") as arquivo:
    json.dump(conta, arquivo, ensure_ascii=False, indent=2)

with open("conta.json", encoding="utf-8") as arquivo:
    recuperada = json.load(arquivo)

print(recuperada["titular"], recuperada["saldo"])
```

> [!question] Preveja antes de rodar
> O programa mostra `José 500.0`. Mas o que estará escrito no arquivo no lugar de `True` e de `None`?

> [!success]- Resposta
> ```json
> {
>   "titular": "José",
>   "saldo": 500.0,
>   "ativa": true,
>   "limite": null
> }
> ```
> O `True` virou `true` e o `None` virou `null`. O arquivo parece um dicionário, mas é **texto** com regras próprias.

## O que aconteceu

```mermaid
flowchart LR
    A[Dicionário] -->|json.dump| B[Texto JSON]
    B -->|json.load| C[Dicionário]
```

> [!info] Serialização
> **Serializar** é converter um objeto do programa em texto, para guardar ou enviar. **Desserializar** é o caminho de volta.

O JSON tem só seis tipos de valor:

| JSON | Python | JavaScript |
| --- | --- | --- |
| `"texto"` | `str` | `string` |
| `10` ou `9.5` | `int` ou `float` | `number` |
| `true` e `false` | `True` e `False` | `true` e `false` |
| `null` | `None` | `null` |
| `[1, 2]` | `list` | `Array` |
| `{"chave": "valor"}` | `dict` | `Object` |

## A mesma ideia em JavaScript

```javascript
const conta = { titular: "José", saldo: 500, ativa: true };

const texto = JSON.stringify(conta);
console.log(texto); // {"titular":"José","saldo":500,"ativa":true}

const recuperada = JSON.parse(texto);
console.log(recuperada.titular); // José
```

Quando a página busca dados com a [[Fetch API]], o `resposta.json()` faz essa conversão por você.

## Armadilhas

> [!warning] JSON não é um dicionário do Python
> - Chaves e textos usam sempre **aspas duplas**.
> - Não há vírgula depois do último item nem comentários.
> - **Datas não existem** no JSON: guarde como texto, por exemplo `"2026-12-24"`.
> - Uma tupla volta como lista, e uma chave numérica volta como texto.

> [!warning] JSON não é banco de dados
> Para mudar um saldo, o programa regrava o arquivo inteiro, e dois programas gravando juntos podem perder dados. Com muitos registros ou vários usuários, use um banco de dados.

> [!info]- E o XML?
> Antes do JSON, o XML era o formato mais comum para trocar dados. Compare o mesmo livro:
>
> ```json
> { "titulo": "Dom Casmurro", "autor": "Machado de Assis" }
> ```
>
> ```xml
> <livro>
>   <titulo>Dom Casmurro</titulo>
>   <autor>Machado de Assis</autor>
> </livro>
> ```
>
> O JSON é mais curto. O XML continua em uso, por exemplo, na nota fiscal eletrônica.

> [!tip]- Copiar um objeto em JavaScript
> Muitos códigos usam `JSON.parse(JSON.stringify(objeto))` para fazer uma cópia independente. Funciona com dados simples, mas uma data vira texto e um campo `undefined` some. Hoje, prefira `structuredClone(objeto)`.

## Pratique

> [!todo] Ache os 4 erros
> Este JSON não abre. O que precisa mudar?
>
> ```text
> {
>   'titular': "Ana",
>   "saldo": 500,00,
>   "ativa": True,
> }
> ```

> [!success]- Resposta
> 1. `'titular'` precisa de aspas duplas.
> 2. O decimal usa ponto: `500.00`.
> 3. `True` é do Python; no JSON, é `true`.
> 4. Sobra uma vírgula depois do último item.
>
> ```json
> {
>   "titular": "Ana",
>   "saldo": 500.00,
>   "ativa": true
> }
> ```

- [ ] Salve uma **lista** com três contas em `contas.json` e mostre a soma dos saldos ao abrir.

## Conexões

- [[Dicionarios|Dicionários em Python]]: a estrutura mais parecida com um objeto JSON
- [[Insomnia]]: enviar e receber JSON para testar uma API
- [[TOON]]: um formato que gasta menos tokens que o JSON em prompts de IA

## Referências

- [json: codificador e decodificador JSON (documentação do Python)](https://docs.python.org/pt-br/3/library/json.html)
- [Trabalhando com JSON (MDN)](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/Scripting/JSON)
- [RFC 8259, a especificação do JSON (em inglês)](https://www.rfc-editor.org/rfc/rfc8259)
