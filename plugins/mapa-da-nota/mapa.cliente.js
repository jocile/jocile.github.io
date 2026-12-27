/* global criarMapa, fetchData */
// Roda no navegador, junto com relacoes.js (veja componentes.js).

const SVG = "http://www.w3.org/2000/svg"
const ETIQUETAS = {
  anterior: "Aula anterior",
  proxima: "Próxima aula",
  contestada: "Esta nota contesta",
}

let mapa // montado na primeira abertura e reaproveitado entre as páginas

const semMovimento = () => matchMedia("(prefers-reduced-motion: reduce)").matches

const enderecoDe = (slug) => {
  const caminho = slug === "index" ? "" : slug.replace(/\/index$/, "/")
  return encodeURI(`${document.body.dataset.basepath ?? ""}/${caminho}`)
}

/** As laterais mudam de nome quando a bússola diz o que a ligação significa. */
const legendas = (slug, zonas) => ({
  acima: "De onde vem",
  abaixo: "Para onde leva",
  esquerda: mapa.temBussola(zonas.esquerda) ? "Apoia ou se parece" : "Relacionadas",
  direita: mapa.temBussola(zonas.direita)
    ? "Contraponto"
    : /^turmas\/.+(?<!\/index)$/.test(slug)
      ? "Na mesma turma"
      : "Na mesma pasta",
})

/**
 * O primeiro parágrafo de verdade: linha longa e com pontuação no fim, o que descarta títulos,
 * células de tabela e a consulta do Dataview. O índice guarda o texto com entidades HTML.
 */
const resumoDe = (nota) => {
  const documento = new DOMParser().parseFromString(nota?.content ?? "", "text/html")
  const linhas = documento.body.textContent.split("\n").map((linha) => linha.trim())
  const texto = linhas.find((linha) => linha.length > 60 && /[.!?:]$/.test(linha)) ?? ""
  return texto.length > 200 ? `${texto.slice(0, 200).replace(/\s+\S*$/, "")}…` : texto
}

function prepararMapa() {
  // `.page-header` é necessário: a prévia dos links copia o topo da página, com o mapa junto.
  const raiz = document.querySelector(".page-header .mapa-da-nota")
  const slugDaPagina = document.body.dataset.slug
  if (!raiz || !slugDaPagina) return
  const janela = raiz.querySelector(".mapa-janela")
  const botoes = raiz.querySelectorAll(".mapa-abrir")

  const quadro = document.querySelector(".graph-outer")
  if (quadro) {
    const noQuadro = raiz.querySelector(".mapa-no-quadro")
    noQuadro.hidden = false
    quadro.append(noQuadro)
    // O texto visível "Todo o site" vem do mapa.css; o rótulo original está em inglês.
    quadro
      .querySelector(".global-graph-icon")
      ?.setAttribute("aria-label", "Todo o site: abrir o gráfico geral")
  }

  const controle = new AbortController()
  const { signal } = controle
  window.addCleanup(() => controle.abort())

  const palco = janela.querySelector(".mapa-palco")
  const linhas = janela.querySelector(".mapa-linhas")
  const centro = janela.querySelector(".mapa-centro")
  const voltar = janela.querySelector(".mapa-voltar")
  // `.mapa-zona` é necessário: as linhas do SVG também têm data-zona.
  const zonaDe = (nome) => janela.querySelector(`.mapa-zona[data-zona="${nome}"]`)

  let indice
  let ativa
  let visitadas = []

  const criarNota = ({ slug, papel, motivo }) => {
    const item = document.createElement("li")
    const link = document.createElement("a")
    link.href = enderecoDe(slug)
    link.dataset.slug = slug
    link.dataset.papel = papel
    link.dataset.noPopover = "true"
    link.dataset.noPrefetch = ""
    if (ETIQUETAS[papel]) {
      const etiqueta = document.createElement("small")
      etiqueta.textContent = ETIQUETAS[papel]
      link.append(etiqueta)
    }
    link.append(mapa.titulo(slug))
    if (motivo) {
      const porque = document.createElement("span")
      porque.className = "mapa-motivo"
      porque.textContent = motivo
      link.append(porque)
    }
    // Como as portas do TheBrain: um ponto embaixo quando a nota leva a outras.
    const adiante = mapa.vizinhanca(slug).abaixo.length
    if (adiante > 0) link.append(document.createElement("i"))
    const leva = adiante > 0 ? `Leva a ${adiante} ${adiante === 1 ? "nota" : "notas"}. ` : ""
    link.title = `${leva}Clique: trazer para o centro. Ctrl+clique: abrir em outra aba.`
    item.append(link)
    return item
  }

  /** Onde o centro fica parado: getBoundingClientRect() mediria o meio da animação. */
  const caixaDoCentro = () => {
    const base = palco.getBoundingClientRect()
    const { offsetLeft, offsetTop, offsetWidth, offsetHeight } = centro
    return new DOMRect(
      base.left + offsetLeft,
      base.top + offsetTop - palco.scrollTop,
      offsetWidth,
      offsetHeight,
    )
  }

  /** Liga o centro às notas visíveis; as que a rolagem escondeu ficam sem linha. */
  const desenharLinhas = () => {
    linhas.replaceChildren()
    if (getComputedStyle(linhas).display === "none") return
    const base = palco.getBoundingClientRect()
    const c = caixaDoCentro()
    const meio = { x: c.left + c.width / 2, y: c.top + c.height / 2 }
    const pontas = {
      acima: (n) => [meio.x, c.top, n.left + n.width / 2, n.bottom, "y"],
      abaixo: (n) => [meio.x, c.bottom, n.left + n.width / 2, n.top, "y"],
      esquerda: (n) => [c.left, meio.y, n.right, n.top + n.height / 2, "x"],
      direita: (n) => [c.right, meio.y, n.left, n.top + n.height / 2, "x"],
    }
    for (const [nome, ponta] of Object.entries(pontas)) {
      const lista = zonaDe(nome).querySelector("ul")
      const visivel = lista.getBoundingClientRect()
      for (const nota of lista.querySelectorAll("a")) {
        const n = nota.getBoundingClientRect()
        const y = n.top + n.height / 2
        if (y < visivel.top || y > visivel.bottom) continue
        const [x1, y1, x2, y2, eixo] = ponta(n)
        const [ax, ay, bx, by] = [x1 - base.left, y1 - base.top, x2 - base.left, y2 - base.top]
        const caminho = document.createElementNS(SVG, "path")
        const curva =
          eixo === "y"
            ? `${ax} ${(ay + by) / 2} ${bx} ${(ay + by) / 2}`
            : `${(ax + bx) / 2} ${ay} ${(ax + bx) / 2} ${by}`
        caminho.setAttribute("d", `M${ax} ${ay} C${curva} ${bx} ${by}`)
        caminho.dataset.zona = nome
        caminho.dataset.papel = nota.dataset.papel
        caminho.dataset.slug = nota.dataset.slug
        linhas.append(caminho)
      }
    }
  }

  const animar = (origem) => {
    if (semMovimento()) return
    // As linhas acendem do centro para fora. O recorte fica no SVG inteiro porque as linhas são
    // redesenhadas durante a animação, quando a janela muda de tamanho ou uma lista rola.
    const { offsetLeft, offsetTop, offsetWidth, offsetHeight } = centro
    const meio = `${offsetLeft + offsetWidth / 2}px ${offsetTop + offsetHeight / 2}px`
    linhas.animate(
      [{ clipPath: `circle(0px at ${meio})` }, { clipPath: `circle(100% at ${meio})` }],
      { duration: 700, easing: "ease-out" },
    )
    if (!origem) return
    const destino = caixaDoCentro()
    const dx = origem.left + origem.width / 2 - (destino.left + destino.width / 2)
    const dy = origem.top + origem.height / 2 - (destino.top + destino.height / 2)
    centro.animate(
      [
        { transform: `translate(${dx}px, ${dy}px) scale(0.6)`, opacity: 0.4 },
        { transform: "none" },
      ],
      { duration: 280, easing: "cubic-bezier(0.2, 0.8, 0.2, 1)" },
    )
    for (const parte of janela.querySelectorAll(".mapa-zona")) {
      parte.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320, easing: "ease-in" })
    }
  }

  const centralizar = (slug, origem) => {
    ativa = slug
    centro.querySelector("h3").textContent = mapa.titulo(slug)
    const resumo = centro.querySelector("p")
    resumo.textContent = resumoDe(indice[slug])
    resumo.hidden = !resumo.textContent
    const ler = centro.querySelector("a")
    ler.href = enderecoDe(slug)
    ler.textContent = slug === slugDaPagina ? "Continuar lendo" : "Ler esta nota"

    const zonas = mapa.vizinhanca(slug)
    const nomes = legendas(slug, zonas)
    for (const [nome, notas] of Object.entries(zonas)) {
      const zona = zonaDe(nome)
      zona.hidden = notas.length === 0
      zona.querySelector("h3").textContent = nomes[nome]
      const lista = zona.querySelector("ul")
      lista.replaceChildren(...notas.map(criarNota))
      lista.scrollTop = 0
    }
    voltar.disabled = visitadas.length === 0
    palco.scrollTop = 0
    centro.scrollIntoView({ block: "nearest" })
    desenharLinhas()
    animar(origem)
    centro.querySelector("h3").focus({ preventScroll: true })
  }

  const abrirMapa = async () => {
    indice = await fetchData
    mapa ??= criarMapa(indice)
    if (signal.aborted) return
    if (!mapa.existe(slugDaPagina)) {
      for (const botao of botoes) botao.hidden = true
      return
    }
    visitadas = []
    janela.showModal()
    centralizar(slugDaPagina)
  }

  const semAtalho = (evento) =>
    evento.button === 0 && !evento.ctrlKey && !evento.metaKey && !evento.shiftKey && !evento.altKey

  for (const botao of botoes) botao.addEventListener("click", abrirMapa, { signal })
  janela.querySelector(".mapa-fechar").addEventListener("click", () => janela.close(), { signal })
  voltar.addEventListener("click", () => visitadas.length && centralizar(visitadas.pop()), {
    signal,
  })
  janela.addEventListener(
    "click",
    (evento) => {
      if (evento.target === janela) return janela.close() // clique fora, no fundo
      const link = evento.target.closest("a")
      if (!link || !semAtalho(evento)) return
      if (link.dataset.slug) {
        // O roteador do Quartz ouve na window: sem isto, ele abriria a nota.
        evento.preventDefault()
        evento.stopPropagation()
        visitadas.push(ativa)
        return centralizar(link.dataset.slug, link.getBoundingClientRect())
      }
      janela.close()
      if (ativa === slugDaPagina) {
        evento.preventDefault()
        evento.stopPropagation()
      }
    },
    { signal },
  )

  const destacar = (evento) => {
    const slug = evento.target.closest?.("a[data-slug]")?.dataset.slug
    for (const linha of linhas.children) {
      linha.toggleAttribute("data-destaque", linha.dataset.slug === slug)
    }
  }
  palco.addEventListener("pointerover", destacar, { signal })
  palco.addEventListener("focusin", destacar, { signal })
  palco.addEventListener("scroll", desenharLinhas, { signal, capture: true, passive: true })

  const tamanho = new ResizeObserver(() => janela.open && desenharLinhas())
  tamanho.observe(palco)
  window.addCleanup(() => tamanho.disconnect())
}

document.addEventListener("nav", prepararMapa)
document.addEventListener("prenav", () => document.querySelector(".mapa-janela[open]")?.close())
