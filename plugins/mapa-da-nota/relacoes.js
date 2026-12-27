/**
 * Regras do mapa, sem nada de tela: dado o índice do site, diz quem fica acima, abaixo,
 * à esquerda e à direita de cada nota. As posições seguem o TheBrain:
 *
 * - acima: a pasta da nota e as notas que só a citam (de onde ela vem);
 * - abaixo: o conteúdo da pasta e as notas que ela cita (para onde leva);
 * - esquerda: aula anterior, próxima aula e notas que se citam mutuamente;
 * - direita: as irmãs, que dividem a mesma pasta.
 *
 * A bússola de ideias (campo `bussola` do índice, veja bussola.js) manda nas ligações que declara:
 * de onde vem fica acima, o que apoia à esquerda, o que contesta à direita e para onde leva abaixo.
 * A ligação também vale na volta, na nota de destino. Numa lateral com bússola só entra o que foi
 * declarado, além das aulas vizinhas: assim, uma citação comum não passa por apoio.
 *
 * Cada nota aparece uma vez só, na primeira regra que a alcança.
 *
 * Este arquivo vai para o navegador como texto: não use `import` aqui.
 */
export function criarMapa(indice) {
  const slugs = Object.keys(indice).filter((slug) => !slug.startsWith("tags/"))
  const existe = new Set(slugs)
  const ordem = new Intl.Collator("pt-BR", { numeric: true })
  const titulo = (slug) => indice[slug]?.title || slug
  const porTitulo = (a, b) => ordem.compare(titulo(a), titulo(b)) || ordem.compare(a, b)

  /** Links para pastas chegam como `pasta/` ou `pasta`; no índice elas são `pasta/index`. */
  const resolver = (link) => {
    const limpo = link.replace(/^\/+|\/+$/g, "")
    return [limpo, limpo ? `${limpo}/index` : "index"].find((slug) => existe.has(slug))
  }

  /** O `index` mais próximo acima da nota. Pastas sem `index` são puladas. */
  const acharPasta = (slug) => {
    const partes = slug.split("/")
    if (partes.at(-1) === "index") partes.pop()
    while (partes.length > 0) {
      partes.pop()
      const candidata = [...partes, "index"].join("/")
      if (existe.has(candidata) && candidata !== slug) return candidata
    }
    return undefined
  }

  const saidas = new Map(slugs.map((slug) => [slug, new Set()]))
  const entradas = new Map(slugs.map((slug) => [slug, new Set()]))
  const pastaDe = new Map()
  const conteudo = new Map()

  const OPOSTO = { acima: "abaixo", abaixo: "acima", esquerda: "esquerda", direita: "direita" }
  const semBussola = () => ({ acima: [], abaixo: [], esquerda: [], direita: [] })
  const declaradas = new Map(slugs.map((slug) => [slug, semBussola()]))
  const recebidas = new Map(slugs.map((slug) => [slug, semBussola()]))
  const motivos = new Map(slugs.map((slug) => [slug, new Map()]))

  for (const slug of slugs) {
    for (const link of indice[slug].links ?? []) {
      const destino = resolver(link)
      if (!destino || destino === slug) continue
      saidas.get(slug).add(destino)
      entradas.get(destino).add(slug)
    }
    for (const [lado, ligacoes] of Object.entries(indice[slug].bussola ?? {})) {
      for (const { slug: link, motivo } of ligacoes) {
        const destino = resolver(link)
        if (!destino || destino === slug) continue
        declaradas.get(slug)[lado].push(destino)
        recebidas.get(destino)[OPOSTO[lado]].push(slug)
        if (motivo) motivos.get(slug).set(destino, motivo)
      }
    }
    const pasta = acharPasta(slug)
    if (!pasta) continue
    pastaDe.set(slug, pasta)
    conteudo.set(pasta, [...(conteudo.get(pasta) ?? []), slug])
  }

  /** Aulas têm arquivo `ucN.NN - Título`; a sequência é a ordem desses números na pasta. */
  const numeroDaAula = (slug) => {
    const achado = /^uc(\d+)\.(\d+)/i.exec(slug.split("/").at(-1))
    return achado ? Number(achado[1]) * 1000 + Number(achado[2]) : undefined
  }
  const aulasVizinhas = (slug) => {
    if (numeroDaAula(slug) === undefined) return {}
    const aulas = (conteudo.get(pastaDe.get(slug)) ?? [])
      .filter((outra) => numeroDaAula(outra) !== undefined)
      .sort((a, b) => numeroDaAula(a) - numeroDaAula(b) || porTitulo(a, b))
    const posicao = aulas.indexOf(slug)
    return { anterior: aulas[posicao - 1], proxima: aulas[posicao + 1] }
  }

  const temBussola = (notas) => notas.some((n) => n.papel === "bussola" || n.papel === "contestada")

  /** A vizinhança de uma nota: quatro listas de `{ slug, papel, motivo? }`. */
  const vizinhanca = (slug) => {
    const zonas = { acima: [], abaixo: [], esquerda: [], direita: [] }
    if (!existe.has(slug)) return zonas
    const usados = new Set([slug])
    const por = (zona, papel, lista) => {
      for (const outra of lista) {
        if (!outra || usados.has(outra)) continue
        usados.add(outra)
        const motivo = motivos.get(slug).get(outra)
        zonas[zona].push(motivo ? { slug: outra, papel, motivo } : { slug: outra, papel })
      }
    }
    const sai = [...saidas.get(slug)].sort(porTitulo)
    const entra = [...entradas.get(slug)].sort(porTitulo)
    const pasta = pastaDe.get(slug)
    const { anterior, proxima } = aulasVizinhas(slug)

    por("acima", "pasta", [pasta])
    por("esquerda", "anterior", [anterior])
    por("esquerda", "proxima", [proxima])
    por("abaixo", "conteudo", [...(conteudo.get(slug) ?? [])].sort(porTitulo))
    // O que a própria nota declara vem antes do que as outras dizem dela.
    for (const lado of Object.keys(zonas)) por(lado, "bussola", declaradas.get(slug)[lado])
    for (const lado of Object.keys(zonas)) {
      por(lado, lado === "direita" ? "contestada" : "bussola", recebidas.get(slug)[lado])
    }
    if (!temBussola(zonas.esquerda)) {
      por(
        "esquerda",
        "mutua",
        sai.filter((outra) => entradas.get(slug).has(outra)),
      )
    }
    por("abaixo", "citada", sai)
    por("acima", "cita", entra)
    if (!temBussola(zonas.direita)) {
      por("direita", "irma", [...(conteudo.get(pasta) ?? [])].sort(porTitulo))
    }
    return zonas
  }

  return { existe: (slug) => existe.has(slug), titulo, vizinhanca, temBussola }
}
