/**
 * Lê a bússola de ideias de cada nota: as linhas com seta da seção "Conexões". O texto da nota é a
 * fonte; o resultado vai para o índice do site, no campo `bussola`, e o mapa o usa nas posições.
 */
const LADOS = { "⬆": "acima", "⬅": "esquerda", "➡": "direita", "⬇": "abaixo" }

const texto = (no) => no.value ?? (no.children ?? []).map(texto).join("")

const links = (no) =>
  no.tagName === "a" && no.properties?.["data-slug"] ? [no] : (no.children ?? []).flatMap(links)

/** O que vem depois do último link: "[[PARA]], porque organiza pelo uso" → "porque organiza…". */
const motivoDe = (item, ultimoLink) => {
  const partes = []
  let passou = false
  const andar = (no) => {
    if (no === ultimoLink) passou = true
    else if (no.children) no.children.forEach(andar)
    else if (passou) partes.push(no.value ?? "")
  }
  andar(item)
  return partes
    .join("")
    .replace(/\s+/g, " ")
    .replace(/^[\s,;:.—–-]+/, "")
    .trim()
}

/** `{ acima: [{ slug, motivo }], … }`, só com os lados preenchidos; sem bússola, `undefined`. */
export function lerBussola(arvore) {
  const lados = {}
  let dentro = false
  const andar = (no) => {
    if (no.tagName === "h2") dentro = texto(no).trim().startsWith("Conexões")
    const lado = dentro && no.tagName === "li" && LADOS[texto(no).trim()[0]]
    if (!lado) return no.children?.forEach(andar)
    const achados = links(no)
    if (achados.length === 0) return
    const motivo = motivoDe(no, achados.at(-1))
    for (const link of achados) {
      const slug = decodeURI(link.properties["data-slug"])
      lados[lado] = [...(lados[lado] ?? []), { slug, motivo }]
    }
  }
  andar(arvore)
  return Object.keys(lados).length > 0 ? lados : undefined
}
