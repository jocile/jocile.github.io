import { lerBussola } from "./bussola.js"

export { MapaDaNota } from "./componentes.js"

/** Roda depois dos links (ordem 60), que marcam cada destino com `data-slug`. */
export default () => ({
  name: "MapaDaNota",
  htmlPlugins: () => [
    () => (arvore, arquivo) => {
      arquivo.data.bussola = lerBussola(arvore)
    },
  ],
  extendContentIndex: ({ fileData }) => ({ bussola: fileData.bussola }),
})
