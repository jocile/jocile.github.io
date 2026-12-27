import assert from "node:assert/strict"
import { test } from "node:test"
import { montarRanking } from "./ranking.js"

const pagina = (slug, ...tags) => ({ slug, tags })
const resumo = (paginas, opcoes) =>
  montarRanking(paginas, opcoes).map((a) => `${a.nome} ${a.total}`)

test("soma as subtags no assunto e conta cada nota uma vez", () => {
  const paginas = [
    pagina("a", "teologia/escatologia", "teologia/cristologia"),
    pagina("b", "teologia"),
    pagina("c", "python"),
  ]
  assert.deepEqual(resumo(paginas), ["Teologia 2", "Python 1"])
})

test("junta grafias com e sem acento e aponta para a tag mais usada", () => {
  const paginas = [pagina("a", "lógica"), pagina("b", "logica/aulas"), pagina("c", "lógica")]
  const [logica] = montarRanking(paginas)
  assert.equal(logica.total, 3)
  assert.deepEqual(logica.tags, ["lógica", "logica"])
})

test("ignora formatos e junta tags pelo prefixo mais longo", () => {
  const paginas = [
    pagina("a", "programador/python/poo", "excalidraw"),
    pagina("b", "programador/algoritmos"),
    pagina("c", "programacao"),
    pagina("d", "python"),
    pagina("e", "python"),
  ]
  const opcoes = {
    ignorar: ["excalidraw"],
    juntar: { "programador/python": "python", programador: "programacao" },
    nomes: { programacao: "Programação" },
  }
  assert.deepEqual(resumo(paginas, opcoes), ["Python 3", "Programação 2"])
  // o link principal é o do próprio assunto, mesmo que a tag juntada tenha mais notas
  const juntadas = montarRanking([...paginas, pagina("f", "programador")], opcoes)
  assert.deepEqual(
    juntadas.map((a) => a.tags),
    [
      ["programacao", "programador"], // empate em 3 notas: vale o nome
      ["python", "programador/python"],
    ],
  )
})

test("prefixo só vale em segmento inteiro", () => {
  const opcoes = { ignorar: ["projeto"] }
  assert.deepEqual(resumo([pagina("a", "projetos"), pagina("b", "projeto/x")], opcoes), [
    "Projetos 1",
  ])
})

test("deixa de fora índices, páginas de tag e notas não listadas", () => {
  const paginas = [
    pagina("index", "python"),
    pagina("notas/index", "python"),
    pagina("tags/python", "python"),
    { slug: "secreta", tags: ["python"], unlisted: true },
    pagina("sem-tags"),
    { slug: "tags-vazias", tags: undefined },
    pagina("notas/a", "python"),
  ]
  assert.deepEqual(resumo(paginas), ["Python 1"])
})

test("respeita o limite e desempata pelo nome", () => {
  const paginas = [pagina("a", "web"), pagina("b", "arte"), pagina("c", "zoo")]
  assert.deepEqual(resumo(paginas, { limite: 2 }), ["Arte 1", "Web 1"])
})
