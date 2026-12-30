---
title: "Mostrar e ocultar elementos com JavaScript"
date: 2025-08-21
draft: false
tags:
  - javascript/dom
  - programacao/desafios
description: "Como fazer um botão que mostra e esconde uma parte da página com JavaScript, com exemplo pronto, comparação de técnicas e dois exercícios."
Parent: "[[Estrutura HTML5]]"
Friend: "[[Display com css]]"
Child: "[[Exemplo api ibge]]"
---

> [!abstract] Resumo
> Vamos criar um botão que **mostra e esconde** o saldo do mini-banco, como nos aplicativos de banco. Depois comparamos as formas de esconder um elemento e praticamos com senha e extrato.

## O saldo que não aparece para todo mundo

Você abre o aplicativo do banco no ônibus. O saldo vem escondido, e um botão mostra o valor. Crie o arquivo `saldo.html`, cole o código e abra no navegador:

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mini-banco</title>
</head>
<body>
  <h1>Mini-banco</h1>

  <button id="botao" type="button" aria-expanded="false" aria-controls="saldo">
    Mostrar saldo
  </button>
  <p id="saldo" hidden>Saldo: R$ 350,00</p>

  <script>
    const botao = document.querySelector("#botao");
    const saldo = document.querySelector("#saldo");

    function alternarSaldo() {
      saldo.hidden = !saldo.hidden;

      if (saldo.hidden) {
        botao.textContent = "Mostrar saldo";
        botao.setAttribute("aria-expanded", "false");
      } else {
        botao.textContent = "Ocultar saldo";
        botao.setAttribute("aria-expanded", "true");
      }
    }

    botao.addEventListener("click", alternarSaldo);
  </script>
</body>
</html>
```

> [!question] Preveja antes de clicar
> O que aparece quando a página abre? E depois de **dois** cliques?

> [!success]- Resposta
> A página abre só com o botão "Mostrar saldo". O primeiro clique mostra o valor e troca o texto do botão para "Ocultar saldo". O segundo volta tudo ao começo.

## Como funciona

```mermaid
flowchart TD
    accTitle: O que acontece a cada clique
    accDescr: O clique inverte o atributo hidden. Se o saldo ficou escondido, o botão passa a dizer Mostrar saldo. Se ficou visível, passa a dizer Ocultar saldo.
    A["Clique no botão"] --> B["Inverte o hidden"]
    B --> C{"Ficou escondido?"}
    C -->|sim| D["Botão: Mostrar saldo"]
    C -->|não| E["Botão: Ocultar saldo"]
```

> [!info] A linha que faz o trabalho
> `saldo.hidden = !saldo.hidden;` lê o estado atual e grava o contrário: o `!` significa "não". Assim, **um botão** resolve, sem uma função para mostrar e outra para esconder. Depois, o `if` só acerta o texto do botão.

> [!warning] Sem parênteses no `addEventListener`
> Escreva `alternarSaldo`, não `alternarSaldo()`. Com parênteses, a função roda na hora em que a página abre, e não no clique.

O `aria-expanded` avisa ao leitor de tela se o conteúdo está aberto ou fechado.

## Qual forma de esconder usar?

| Forma | Como | Quando usar |
| --- | --- | --- |
| **`hidden`** | `saldo.hidden = true` | mostrar ou esconder, sem mais nada |
| **Classe CSS** | `saldo.classList.toggle("fechado")` | há animação ou outra mudança de estilo |
| **`style`** | `saldo.style.display = "none"` | código antigo; ao mostrar, é preciso lembrar qual era o `display` |
| **`<details>`** | só HTML, sem JavaScript | perguntas frequentes e textos longos |

> [!warning] Armadilhas
> - **Esconder não é proteger.** O saldo continua no HTML, e qualquer pessoa o vê com F12. Dado secreto não deve ser enviado para a página antes de o servidor conferir quem pediu.
> - **O CSS vence o `hidden`.** Se o elemento tiver `display: flex` no CSS, ele aparece mesmo escondido. Acrescente `[hidden] { display: none !important; }`.
> - **`null` no console:** o script rodou antes de o elemento existir. Deixe o `<script>` no fim do `<body>`.

## Pratique

**1. Ver a senha.** O campo começa com `type="password"`. O botão troca para `text` e volta. O texto do botão acompanha.

```html
<label for="senha">Senha</label>
<input id="senha" type="password">
<button id="ver" type="button">Ver senha</button>
```

> [!success]- Solução
> ```javascript
> const senha = document.querySelector("#senha");
> const ver = document.querySelector("#ver");
>
> function alternarSenha() {
>   if (senha.type === "password") {
>     senha.type = "text";
>     ver.textContent = "Esconder senha";
>   } else {
>     senha.type = "password";
>     ver.textContent = "Ver senha";
>   }
> }
>
> ver.addEventListener("click", alternarSenha);
> ```

**2. Extrato ou aviso.** Só um dos dois aparece por vez: a lista do extrato ou a frase "O extrato está fechado."

```html
<button id="abrir" type="button">Ver extrato</button>
<ul id="extrato" hidden>
  <li>Depósito: R$ 200,00</li>
  <li>Saque: R$ 80,00</li>
</ul>
<p id="aviso">O extrato está fechado.</p>
```

> [!success]- Solução
> ```javascript
> const abrir = document.querySelector("#abrir");
> const extrato = document.querySelector("#extrato");
> const aviso = document.querySelector("#aviso");
>
> function alternarExtrato() {
>   if (extrato.hidden) {
>     extrato.hidden = false;
>     aviso.hidden = true;
>     abrir.textContent = "Fechar extrato";
>   } else {
>     extrato.hidden = true;
>     aviso.hidden = false;
>     abrir.textContent = "Ver extrato";
>   }
> }
>
> abrir.addEventListener("click", alternarExtrato);
> ```

- [ ] Refazer o extrato com `<details>` e `<summary>`, sem JavaScript, e comparar.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **um botão só basta, porque a página já guarda o estado.**

- ⬆️ **De onde vem:** [[Estrutura HTML5|Estrutura do HTML5]], a página em que o botão e o saldo existem antes de o script agir
- ⬅️ **Apoia:** [[Display com css|Display com CSS]], que explica o `display: none` usado pelo navegador para esconder o elemento
- ⬇️ **Leva a:** [[Exemplo api ibge|Estado e cidade com a API do IBGE]], em que a página muda com dados que vêm de fora

## Referências

- [Atributo `hidden` (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/HTML/Reference/Global_attributes/hidden)
- [`addEventListener` (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/API/EventTarget/addEventListener)
- [Elemento `details` (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/HTML/Reference/Elements/details)
