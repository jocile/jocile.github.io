import fs from "node:fs"
import { h } from "preact"
import { montarRanking } from "./ranking.js"

const css = fs.readFileSync(new URL("./top.css", import.meta.url), "utf-8")

/** Ranking de assuntos na página `pagina`; nas outras, não mostra nada. */
export const TopTopicos = (opcoes = {}) => {
  let guardado // a lista de páginas só muda entre builds

  const Componente = ({ fileData, allFiles }) => {
    if (fileData.slug !== opcoes.pagina) return null
    if (guardado?.allFiles !== allFiles) {
      const paginas = allFiles.map((f) => ({
        slug: f.slug,
        tags: f.frontmatter?.tags,
        unlisted: f.unlisted,
      }))
      guardado = { allFiles, ranking: montarRanking(paginas, opcoes) }
    }
    const { ranking } = guardado
    const raiz = "../".repeat(fileData.slug.split("/").length - 1) || "./"
    const link = (tag, texto) =>
      h("a", { class: "internal", href: encodeURI(`${raiz}tags/${tag}`) }, texto)

    return h(
      "ol",
      { class: "top-topicos" },
      ranking.map(({ nome, total, tags: [principal, ...outras] }) =>
        h(
          "li",
          { key: nome },
          h(
            "span",
            { class: "top-nome" },
            link(principal, nome),
            outras.map((tag) => h("small", { key: tag }, " também em ", link(tag, `#${tag}`))),
          ),
          h("span", { class: "top-total" }, `${total} ${total === 1 ? "nota" : "notas"}`),
          h(
            "span",
            { class: "top-barra", "aria-hidden": "true" },
            h("span", { style: { width: `${(100 * total) / ranking[0].total}%` } }),
          ),
        ),
      ),
    )
  }

  Componente.css = css
  return Componente
}
