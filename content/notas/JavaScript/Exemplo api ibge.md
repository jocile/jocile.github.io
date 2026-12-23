---
title: "Estado e cidade com a API do IBGE"
date: 2026-02-14
draft: false
tags:
  - javascript/api
  - atividade/projeto
description: "Projeto curto em JavaScript: escolher o estado e carregar as cidades com a API de Localidades do IBGE."
---

> [!abstract] Resumo
> Neste projeto criamos dois campos ligados: a pessoa escolhe o **estado**, e a lista de **cidades** aparece sozinha. Os dados vêm da API do IBGE, com a [[Fetch API]].

## O problema: 5 mil cidades

O cadastro do mini-banco pede a cidade do cliente. Se cada um digitar do seu jeito, teremos "Sobral", "sobral" e "Sobral-CE" para o mesmo lugar.

> [!todo] Em dupla, antes do código
> O Brasil tem mais de 5 mil municípios. Vale a pena escrever todos no HTML? E quando um município novo for criado, quem atualiza a página?

A resposta é buscar a lista de quem cuida dela: o **IBGE** oferece esses dados de graça, sem cadastro nem senha.

## O projeto funcionando

Crie o arquivo `ibge.html`, cole o código e abra no navegador:

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Estado e cidade</title>
</head>
<body>
  <h1>Cadastro do cliente</h1>

  <label for="estado">Estado</label>
  <select id="estado">
    <option value="">Carregando...</option>
  </select>

  <label for="cidade">Cidade</label>
  <select id="cidade" disabled>
    <option value="">Escolha o estado</option>
  </select>

  <p id="aviso" role="status"></p>

  <script>
    const API = "https://servicodados.ibge.gov.br/api/v1/localidades";
    const campoEstado = document.querySelector("#estado");
    const campoCidade = document.querySelector("#cidade");
    const aviso = document.querySelector("#aviso");

    async function buscarJson(url) {
      const resposta = await fetch(url);
      if (!resposta.ok) {
        throw new Error(`Erro HTTP ${resposta.status}`);
      }
      return resposta.json();
    }

    function preencher(campo, titulo, itens, chave) {
      campo.replaceChildren(new Option(titulo, ""));
      for (const item of itens) {
        campo.add(new Option(item.nome, item[chave]));
      }
    }

    async function carregarEstados() {
      try {
        const estados = await buscarJson(`${API}/estados?orderBy=nome`);
        preencher(campoEstado, "Selecione", estados, "sigla");
      } catch (erro) {
        aviso.textContent = "Não foi possível carregar os estados.";
      }
    }

    async function carregarCidades() {
      const uf = campoEstado.value;
      aviso.textContent = "";
      campoCidade.disabled = true;
      preencher(campoCidade, uf ? "Carregando..." : "Escolha o estado", [], "id");
      if (!uf) return;

      try {
        const cidades = await buscarJson(`${API}/estados/${uf}/municipios?orderBy=nome`);
        if (uf !== campoEstado.value) return;
        preencher(campoCidade, "Selecione", cidades, "id");
        campoCidade.disabled = false;
      } catch (erro) {
        if (uf !== campoEstado.value) return;
        aviso.textContent = "Não foi possível carregar as cidades. Tente de novo.";
      }
    }

    campoEstado.addEventListener("change", carregarCidades);
    carregarEstados();
  </script>
</body>
</html>
```

Escolha **Ceará** e confira: a lista traz 184 cidades, de Abaiara a Viçosa do Ceará.

## Como funciona

| Trecho | O que faz |
| --- | --- |
| `addEventListener("change", ...)` | chama a função quando a pessoa troca o estado |
| `${API}/estados/${uf}/municipios` | monta o endereço com a sigla escolhida |
| `replaceChildren(...)` | apaga as cidades do estado anterior |
| `new Option(texto, valor)` | cria uma opção: a pessoa vê o nome, e o formulário envia o código do IBGE |

> [!question] Por que comparar `uf !== campoEstado.value`?
> Imagine que a pessoa escolhe Minas Gerais e troca rápido para o Acre. Os dois pedidos saem quase juntos. O que acontece se o de Minas chegar por último?

> [!success]- Resposta
> Sem a comparação, as cidades de Minas apareceriam com o Acre selecionado. A linha descarta a resposta que chegou atrasada.

## Mostre a região da cidade

Cada cidade tem mais dados. Acrescente antes de `carregarEstados();`:

```javascript
campoCidade.addEventListener("change", async () => {
  const id = campoCidade.value;
  aviso.textContent = "";
  if (!id) return;

  try {
    const cidade = await buscarJson(`${API}/municipios/${id}`);
    if (id !== campoCidade.value) return;
    const regiao = cidade["regiao-imediata"];
    aviso.textContent = `${cidade.nome} fica na região de ${regiao.nome}.`;
  } catch (erro) {
    aviso.textContent = "Não foi possível buscar a cidade.";
  }
});
```

Usamos colchetes em `cidade["regiao-imediata"]` porque o nome tem hífen. Com ponto, o JavaScript entenderia uma subtração.

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Estado inexistente não dá erro.** A API responde `200` com uma lista vazia. Conferir só o status não basta: olhe também se vieram dados.
> - **Nem todo campo vem preenchido.** Em municípios recentes, como Boa Esperança do Norte (MT), o campo `microrregiao` vem `null`. Por isso usamos `regiao-imediata`.
> - **Evite montar as opções com `innerHTML`.** Se o texto vier de fora com código HTML, o navegador pode executá-lo. `new Option` e `textContent` tratam tudo como texto.
> - **Você depende de um serviço externo.** Se o IBGE sair do ar, o cadastro para. Em um sistema real, guarde uma cópia da lista no seu banco e atualize de tempos em tempos.
> - **A tela não garante o dado.** O servidor precisa conferir a cidade recebida, porque alguém pode enviar o formulário sem usar a sua página.

## Pratique

- [ ] Deixe Ceará já escolhido quando a página abrir.
- [ ] Mostre no aviso quantas cidades o estado tem.
- [ ] Desligue a internet, troque o estado e veja a mensagem de erro.

> [!success]- Solução do Ceará já escolhido
> Em `carregarEstados`, logo depois de `preencher(...)`:
>
> ```javascript
> campoEstado.value = "CE";
> carregarCidades();
> ```

## Conexões

- **Antes desta:** [[Fetch API]]
- **Formulários em HTML:** [[Formularios|Formulários]]
- **Testar o endereço antes de programar:** [[Insomnia]]
- **Guardar os dados:** [[Python com SQLite]]

## Referências

- [API de Localidades do IBGE](https://servicodados.ibge.gov.br/api/docs/localidades)
- [Select de cidades a partir do estado (vídeo)](https://www.youtube.com/watch?v=L_dP5dgfgt8)
- Versão feita na turma de Programador Web 2026: [código](https://github.com/jocile/programadorweb2026/blob/main/exercicios/ibge-fetch.html) e [página](https://jocile.github.io/programadorweb2026/exercicios/ibge-fetch.html)
