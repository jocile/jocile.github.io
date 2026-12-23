---
title: "Fetch API"
date: 2026-02-14
draft: false
tags:
  - javascript/api
  - web
description: "Como buscar e enviar dados com fetch em JavaScript, usando async/await e tratando os erros."
---

> [!abstract] Resumo
> A **Fetch API** permite que uma página converse com um servidor sem recarregar. Nesta nota buscamos dados reais do IBGE, tratamos os erros e enviamos dados com `POST`. Não é preciso instalar nada: o `fetch` já vem no navegador.

## Quantas cidades tem o Ceará?

Abra o [jocile.com](https://jocile.com), aperte **F12**, vá até a aba **Console** e cole o código. Se o navegador bloquear a colagem, siga o aviso que ele mostra. Alguns sites, por segurança, não deixam o console buscar dados de fora.

```javascript
const resposta = await fetch("https://servicodados.ibge.gov.br/api/v1/localidades/estados/CE/municipios");
const cidades = await resposta.json();

console.log(resposta.status);
console.log(cidades.length);
console.log(cidades[0].nome);
```

> [!question] Preveja antes de rodar
> A primeira linha impressa é um número. O que ele indica?

> [!success]- Resposta
> O resultado é `200`, `184` e `Abaiara`. O **200** é o status HTTP: deu tudo certo. O Ceará tem 184 municípios, e o primeiro da lista é Abaiara.

## O que aconteceu

```mermaid
sequenceDiagram
    participant P as Página
    participant S as Servidor do IBGE
    P->>S: GET /estados/CE/municipios
    Note over P: a página continua funcionando
    S-->>P: status 200 e texto em JSON
    Note over P: resposta.json() converte o texto em lista
```

> [!info] Promessa
> A resposta demora, e o JavaScript não fica parado esperando. O `fetch` devolve na hora uma **promessa** (*Promise*): um aviso de que o resultado virá depois. O `await` espera a promessa se cumprir antes de seguir para a próxima linha.

São duas esperas, por isso dois `await`:

1. `await fetch(...)`: chegaram o status e os cabeçalhos.
2. `await resposta.json()`: chegou o conteúdo, já convertido em objeto JavaScript.

## A mesma busca com then

Em muitos códigos você vai encontrar o estilo com `.then()`. Ele faz a mesma coisa:

```javascript
fetch("https://servicodados.ibge.gov.br/api/v1/localidades/estados/CE/municipios")
  .then((resposta) => resposta.json())
  .then((cidades) => console.log(cidades.length))
  .catch((erro) => console.error("Falhou:", erro.message));
```

Prefira `async/await` em código novo: a leitura segue de cima para baixo, como no resto do programa.

## Trate os erros

> [!question] Preveja
> O endereço abaixo está errado: falta o "s" de `estados`. O `catch` vai ser executado?
>
> ```javascript
> try {
>   const resposta = await fetch("https://servicodados.ibge.gov.br/api/v1/localidades/estado");
>   console.log("Chegou:", resposta.status);
> } catch (erro) {
>   console.log("Caiu no catch");
> }
> ```

> [!success]- Resposta
> Não. Aparece `Chegou: 404`. Para o `fetch`, o servidor respondeu, então a promessa foi cumprida. O `catch` só pega falhas de rede, como a internet cair.

Por isso conferimos `resposta.ok`, que é verdadeiro para status de 200 a 299:

```javascript
async function buscarJson(url) {
  const resposta = await fetch(url, { signal: AbortSignal.timeout(8000) });
  if (!resposta.ok) {
    throw new Error(`Erro HTTP ${resposta.status}`);
  }
  return resposta.json();
}

try {
  const estados = await buscarJson("https://servicodados.ibge.gov.br/api/v1/localidades/estados");
  console.log(estados.length);
} catch (erro) {
  console.error("Não foi possível buscar:", erro.message);
}
```

O `AbortSignal.timeout(8000)` desiste depois de 8 segundos. Sem ele, a página pode esperar por muito tempo um servidor travado.

## Envie dados com POST

Para enviar, o `fetch` recebe um segundo argumento com as configurações. O JSONPlaceholder é um serviço gratuito de treino: ele responde como se tivesse gravado, mas não guarda nada.

```javascript
const cliente = { nome: "Ana", cidade: "Sobral" };

const resposta = await fetch("https://jsonplaceholder.typicode.com/posts", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(cliente),
});

console.log(resposta.status);
console.log(await resposta.json());
```

O status é `201` (criado), e a resposta traz o cliente com um `id`.

| Configuração | Para quê |
| --- | --- |
| `method` | a ação: `GET` (padrão), `POST`, `PUT` ou `DELETE` |
| `headers` | informações sobre o pedido, como o formato dos dados |
| `body` | os dados, sempre como texto; `JSON.stringify` faz a conversão |

## E o jQuery?

Antes do `fetch`, era comum usar o `$.ajax` da biblioteca **jQuery**. Você ainda vai encontrá-lo em sistemas antigos:

| | `fetch` | `$.ajax` do jQuery |
| --- | --- | --- |
| Instalação | já vem no navegador | precisa carregar a biblioteca |
| JSON | você chama `.json()` | converte sozinho |
| Erro 404 ou 500 | confira `resposta.ok` | cai direto em `.fail()` |

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Esquecer o segundo `await`.** Sem ele, `cidades` é uma promessa, e `cidades.length` dá `undefined`.
> - **CORS.** O navegador bloqueia a leitura quando o servidor não autoriza outros sites. O erro aparece no console, e a solução está no servidor, não no seu `fetch`.
> - **Nunca coloque senha ou chave secreta no JavaScript da página.** Qualquer visitante consegue ler. Guarde no servidor, como em [[Autenticacao e autorizacao com Flask]].
> - **`await` solto só funciona no console e em módulos.** Em um `<script>` comum, coloque o código dentro de uma `async function`.

## Pratique

- [ ] Mostre quantos municípios tem São Paulo.
- [ ] Use `buscarJson` com um endereço errado e leia a mensagem.
- [ ] Imprima só os nomes das cidades do Ceará que começam com "S".

> [!success]- Solução das cidades com "S"
> ```javascript
> const lista = await buscarJson("https://servicodados.ibge.gov.br/api/v1/localidades/estados/CE/municipios");
> const comS = lista.filter((cidade) => cidade.nome.startsWith("S"));
> console.log(comS.map((cidade) => cidade.nome));
> ```

## Conexões

- **Próxima:** [[Exemplo api ibge|Estado e cidade com a API do IBGE]]
- **Testar APIs sem programar:** [[Insomnia]]
- **Do outro lado:** [[WebApp com flask]]

## Referências

- [Usando Fetch (MDN)](https://developer.mozilla.org/pt-BR/docs/Web/API/Fetch_API/Using_Fetch)
- [Requisições Ajax com a Fetch API (vídeo)](https://www.youtube.com/watch?v=XHLb3yCIhdc)
