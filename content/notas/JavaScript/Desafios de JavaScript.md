---
title: "Desafios de JavaScript com o mini-banco"
date: 2026-04-17
draft: false
tags:
  - javascript/exercicios
  - programacao/desafios
description: "Quatro desafios curtos de JavaScript com o mini-banco, para treinar laços, textos e condicionais, com solução e casos de teste."
Parent: "[[Conceito de logica de programacao]]"
Friend: "[[Condicionais com Python]]"
Child: "[[Fetch API]]"
---

> [!abstract] Resumo
> Quatro problemas de um banco pequeno para treinar **laços**, **textos** e **condicionais**. O primeiro resolvemos juntos; os outros três são seus, com casos de teste e solução escondida.

Para rodar, abra o navegador, aperte **F12**, vá até a aba **Console** e cole o código.

## 1. Quantos movimentos no dia? (resolvido)

Quatro clientes passaram pelo caixa. A lista guarda quantos movimentos cada um fez, e o gerente quer o total do dia.

```javascript
const movimentos = [4, 2, 0, 5];
let total = 0;

for (const quantidade of movimentos) {
  total += quantidade;
}

console.log(`${total} movimentos no dia`);
```

> [!question] Preveja antes de rodar
> O que aparece na tela? E se a segunda linha fosse só `let total;`, sem o zero?

> [!success]- Resposta
> Aparece `11 movimentos no dia`. Sem o zero, aparece `NaN movimentos no dia`: a variável começa como `undefined`, e `undefined + 4` não é um número (*Not a Number*).

> [!info] Acumulador
> É a variável que começa com um valor neutro e cresce a cada volta do laço. O próximo desafio usa a mesma ideia.

## 2. Saldo a partir do extrato

O extrato chega como **texto**, com os movimentos separados por ponto e vírgula. Escreva `calcularSaldo(extrato)`, que começa em zero, soma os depósitos e subtrai os saques. Um tipo desconhecido deve gerar um erro, e não ser ignorado.

| Extrato | Resultado |
| --- | --- |
| `"deposito:200;saque:80;deposito:35"` | `155` |
| `"saque:40; deposito:100"` | `60` |
| `"pix:50"` | erro: `Movimento desconhecido: pix` |

> [!tip]- Dica
> `split(";")` separa os movimentos, e `split(":")` separa o tipo do valor. Repare no espaço do segundo exemplo: `trim()` resolve.

> [!success]- Solução
> ```javascript
> function calcularSaldo(extrato) {
>   let saldo = 0;
>
>   for (const movimento of extrato.split(";")) {
>     const [tipo, texto] = movimento.trim().split(":");
>     const valor = Number(texto);
>
>     if (tipo === "deposito") {
>       saldo += valor;
>     } else if (tipo === "saque") {
>       saldo -= valor;
>     } else {
>       throw new Error(`Movimento desconhecido: ${tipo}`);
>     }
>   }
>
>   return saldo;
> }
>
> console.log(calcularSaldo("deposito:200;saque:80;deposito:35")); // 155
> ```

## 3. Desconto por faixa

O mini-banco desconta uma contribuição do salário, com regra inventada para treino: **5%** sobre a parte até R$ 3.000 e **10%** só sobre o que passar disso. Escreva `calcularDesconto(salario)`.

| Salário | Conta | Desconto |
| --- | --- | --- |
| 2000 | 5% de 2000 | `100.00` |
| 3000 | 5% de 3000 | `150.00` |
| 3500 | 150 + 10% de 500 | `200.00` |
| 5000 | 150 + 10% de 2000 | `350.00` |

> [!success]- Solução
> ```javascript
> function calcularDesconto(salario) {
>   const limite = 3000;
>
>   if (salario <= limite) {
>     return salario * 0.05;
>   }
>   return limite * 0.05 + (salario - limite) * 0.1;
> }
>
> console.log(calcularDesconto(3500).toFixed(2)); // 200.00
> ```
> O erro mais comum é escrever `salario * 0.1` no segundo caso. O desconto de quem ganha 3500 iria a 350, porque os 10% cairiam sobre o salário inteiro.

## 4. As cédulas do caixa eletrônico

O caixa tem cédulas de **100, 50, 20 e 10** e deve entregar a **menor quantidade** delas. Escreva `separarCedulas(valor)`, que recusa valores que não dá para pagar.

| Saque | Resultado |
| --- | --- |
| 280 | `["2x100", "1x50", "1x20", "1x10"]` |
| 90 | `["1x50", "2x20"]` |
| 15 | erro: `Digite um valor múltiplo de 10` |

> [!tip]- Dica
> Comece pela maior cédula. `Math.floor(valor / cedula)` diz quantas cabem, e `valor % cedula` diz quanto falta.

> [!success]- Solução
> ```javascript
> function separarCedulas(valor) {
>   if (!Number.isInteger(valor) || valor <= 0 || valor % 10 !== 0) {
>     throw new Error("Digite um valor múltiplo de 10");
>   }
>
>   const resultado = [];
>   let resto = valor;
>
>   for (const cedula of [100, 50, 20, 10]) {
>     const quantidade = Math.floor(resto / cedula);
>     if (quantidade > 0) {
>       resultado.push(`${quantidade}x${cedula}`);
>     }
>     resto = resto % cedula;
>   }
>
>   return resultado;
> }
>
> console.log(separarCedulas(280)); // ["2x100", "1x50", "1x20", "1x10"]
> ```

## Armadilhas

> [!warning] Cuidado
> - **Texto no lugar de número.** `"50" + 10` dá `"5010"`. Converta com `Number()` antes de somar.
> - **Centavos.** `0.1 + 0.2` dá `0.30000000000000004`. Em sistemas de verdade, guarde o dinheiro em centavos, com números inteiros.
> - **Começar pela maior cédula nem sempre funciona.** Se faltarem as de 10, um saque de 60 usa uma de 50 e trava nos 10 restantes, mas três de 20 resolveriam.

## Vá além

- [ ] Faça `calcularSaldo` recusar um saque maior que o saldo.
- [ ] Mude a lista de cédulas para `[50, 20]`, peça 60 e explique o resultado.
- [ ] Junte os desafios 2 e 4: o caixa só entrega cédulas se houver saldo.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **laço, condicional e texto já resolvem problemas reais de um banco.**

- ⬆️ **De onde vem:** [[Conceito de logica de programacao|Conceito de lógica de programação]], com o método de achar entradas e saídas antes do código
- ⬅️ **Parecido:** [[Condicionais com Python]], que decide o saque do mesmo mini-banco em outra linguagem
- ⬇️ **Leva a:** [[Fetch API]], para trocar as listas escritas à mão por dados de um servidor

## Referências

- [Laços e iterações (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript/Guide/Loops_and_iteration)
- [String.prototype.split() (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript/Reference/Global_Objects/String/split)
