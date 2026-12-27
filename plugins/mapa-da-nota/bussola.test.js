import assert from "node:assert/strict"
import { test } from "node:test"
import { lerBussola } from "./bussola.js"

const t = (value) => ({ type: "text", value })
const el = (tagName, ...children) => ({ type: "element", tagName, properties: {}, children })
const link = (slug) => ({ ...el("a", t(slug)), properties: { "data-slug": slug } })
const raiz = (...children) => ({ type: "root", children })
const seta = (emoji, ...resto) => el("li", t(`${emoji} `), el("strong", t("Lado:")), ...resto)

test("lê cada lado com o motivo que vem depois do link", () => {
  const arvore = raiz(
    el("h2", t("Conexões")),
    el(
      "ul",
      seta("⬆️", link("a/origem"), t(", que compara os dois")),
      seta("➡️", link("b"), t(" e "), link("c"), t(", porque "), el("em", t("não")), t(" cabe")),
    ),
  )
  assert.deepEqual(lerBussola(arvore), {
    acima: [{ slug: "a/origem", motivo: "que compara os dois" }],
    direita: [
      { slug: "b", motivo: "porque não cabe" },
      { slug: "c", motivo: "porque não cabe" },
    ],
  })
})

test("setas fora de Conexões, linhas sem link e links comuns não contam", () => {
  const arvore = raiz(
    el("h2", t("Resumo")),
    el("ul", seta("⬆️", link("x"))),
    el("h2", t("Conexões")),
    el("ul", seta("⬅️", t("nenhuma ainda")), el("li", link("y"))),
    el("h2", t("Referências")),
    el("ul", seta("⬇️", link("z"))),
  )
  assert.equal(lerBussola(arvore), undefined)
})
