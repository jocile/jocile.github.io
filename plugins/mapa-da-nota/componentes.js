import fs from "node:fs"
import { h } from "preact"

const ler = (arquivo) => fs.readFileSync(new URL(arquivo, import.meta.url), "utf-8")

const icone = (caminho) =>
  h(
    "svg",
    {
      viewBox: "0 0 24 24",
      width: 18,
      height: 18,
      fill: "none",
      stroke: "currentColor",
      "stroke-width": 2,
      "stroke-linecap": "round",
      "stroke-linejoin": "round",
      "aria-hidden": "true",
    },
    h("path", { d: caminho }),
  )

const zona = (nome) =>
  h(
    "section",
    { class: "mapa-zona", "data-zona": nome, hidden: true },
    h("h3", null),
    h("ul", null),
  )

/** Botão no gráfico da nota e a janela do mapa, que o script preenche ao abrir. */
export const MapaDaNota = () => {
  const Componente = () =>
    h(
      "div",
      { class: "mapa-da-nota" },
      h(
        "button",
        {
          type: "button",
          class: "mapa-abrir",
          title: "Ampliar: mapa desta nota",
          "aria-label": "Abrir o mapa desta nota em tela grande",
          "aria-haspopup": "dialog",
        },
        icone("M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"),
      ),
      h(
        "dialog",
        { class: "mapa-janela", "aria-labelledby": "mapa-titulo" },
        h(
          "header",
          { class: "mapa-topo" },
          h("h2", { id: "mapa-titulo" }, "Mapa da nota"),
          h(
            "button",
            { type: "button", class: "mapa-voltar", disabled: true },
            icone("M19 12H5M12 19l-7-7 7-7"),
            "Voltar",
          ),
          h(
            "button",
            { type: "button", class: "mapa-fechar", "aria-label": "Fechar o mapa" },
            icone("M18 6L6 18M6 6l12 12"),
          ),
        ),
        h(
          "div",
          { class: "mapa-palco" },
          h("svg", { class: "mapa-linhas", "aria-hidden": "true" }),
          zona("acima"),
          zona("esquerda"),
          h(
            "div",
            { class: "mapa-centro" },
            h("h3", { tabindex: -1 }),
            h("p", null),
            h("a", { "data-no-popover": "true" }, "Ler esta nota"),
          ),
          zona("abaixo"),
          zona("direita"),
        ),
      ),
    )

  Componente.css = ler("./mapa.css")
  // As regras vão junto com o script, na mesma função, para rodarem no navegador.
  Componente.afterDOMLoaded = `(() => {
${ler("./relacoes.js").replace("export function", "function")}
${ler("./mapa.cliente.js")}
})()`
  return Componente
}
