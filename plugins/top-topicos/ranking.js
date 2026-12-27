const semAcento = (texto) =>
  texto
    .toLowerCase()
    .normalize("NFD")
    .replace(/\p{Diacritic}/gu, "")

const comecaPor = (tag, prefixo) => tag === prefixo || tag.startsWith(`${prefixo}/`)

/**
 * Conta notas por assunto. O assunto é o primeiro segmento da tag, sem diferença de acento
 * ("teologia/escatologia" conta em "teologia"; "lógica" e "logica" são o mesmo assunto).
 */
export function montarRanking(paginas, opcoes = {}) {
  const ignorar = new Set((opcoes.ignorar ?? []).map(semAcento))
  const nomes = opcoes.nomes ?? {}
  // do prefixo mais longo para o mais curto: "programador/python" antes de "programador"
  const juntar = Object.entries(opcoes.juntar ?? {})
    .map(([de, para]) => [semAcento(de), semAcento(para)])
    .sort((a, b) => b[0].length - a[0].length)

  const assuntos = new Map()
  for (const { slug, tags, unlisted } of paginas) {
    if (unlisted || !tags || /(^|\/)index$|^tags\//.test(slug)) continue
    for (const tag of tags) {
      const normal = semAcento(tag)
      const raiz = normal.split("/")[0]
      const [de, chave] = juntar.find(([de]) => comecaPor(normal, de)) ?? [raiz, raiz]
      if (ignorar.has(chave)) continue

      if (!assuntos.has(chave)) assuntos.set(chave, { notas: new Set(), grafias: new Map() })
      const { notas, grafias } = assuntos.get(chave)
      notas.add(slug)
      const grafia = tag.split("/").slice(0, de.split("/").length).join("/")
      grafias.set(grafia, (grafias.get(grafia) ?? new Set()).add(slug))
    }
  }

  return [...assuntos]
    .map(([chave, { notas, grafias }]) => ({
      nome: nomes[chave] ?? chave[0].toUpperCase() + chave.slice(1).replaceAll("-", " "),
      total: notas.size,
      // as páginas de tag que somam o total: primeiro a do próprio assunto, na grafia mais usada
      tags: [...grafias]
        .sort(
          (a, b) =>
            (semAcento(b[0]) === chave) - (semAcento(a[0]) === chave) || b[1].size - a[1].size,
        )
        .map(([grafia]) => grafia),
    }))
    .sort((a, b) => b.total - a.total || a.nome.localeCompare(b.nome, "pt-BR"))
    .slice(0, opcoes.limite ?? 10)
}
