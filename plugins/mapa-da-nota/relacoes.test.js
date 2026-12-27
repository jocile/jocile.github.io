import assert from "node:assert/strict"
import { test } from "node:test"
import { criarMapa } from "./relacoes.js"

const nota = (title, links = []) => ({ title, links })
const indice = {
  index: nota("Início"),
  "turmas/logica/index": nota("Lógica", ["turmas/logica/uc1.10---saldo"]),
  "turmas/logica/uc1.9---funcoes": nota("uc1.9 - Funções"),
  "turmas/logica/uc1.10---saldo": nota("uc1.10 - Saldo", ["notas/colab"]),
  "turmas/logica/uc1.11---contas": nota("uc1.11 - Contas", [
    "notas/colab",
    "turmas/logica/",
    "turmas/logica/uc1.10---saldo",
    "nao-existe",
    "turmas/logica/uc1.11---contas",
  ]),
  "notas/colab": nota("Colab", ["notas/python"]),
  "notas/python": nota("Python", ["notas/colab"]),
  "notas/sozinha": nota("Sozinha"),
  "tags/python": nota("python", ["notas/python"]),
}
const mapa = criarMapa(indice)
const zona = (slug, nome) => mapa.vizinhanca(slug)[nome].map((v) => `${v.papel}:${v.slug}`)

test("aula: turma acima, aulas vizinhas à esquerda e conceitos abaixo", () => {
  const aula = "turmas/logica/uc1.10---saldo"
  assert.deepEqual(zona(aula, "acima"), ["pasta:turmas/logica/index"])
  assert.deepEqual(zona(aula, "esquerda"), [
    "anterior:turmas/logica/uc1.9---funcoes",
    "proxima:turmas/logica/uc1.11---contas",
  ])
  assert.deepEqual(zona(aula, "abaixo"), ["citada:notas/colab"])
})

test("a sequência das aulas é numérica, não alfabética", () => {
  assert.deepEqual(zona("turmas/logica/uc1.9---funcoes", "esquerda"), [
    "proxima:turmas/logica/uc1.10---saldo",
  ])
})

test("irmãs não repetem as aulas que já estão à esquerda", () => {
  assert.deepEqual(zona("turmas/logica/uc1.11---contas", "direita"), [
    "irma:turmas/logica/uc1.9---funcoes",
  ])
})

test("notas que se citam mutuamente ficam à esquerda; quem só cita fica acima", () => {
  assert.deepEqual(zona("notas/colab", "esquerda"), ["mutua:notas/python"])
  assert.deepEqual(zona("notas/colab", "acima"), [
    "pasta:index",
    "cita:turmas/logica/uc1.10---saldo",
    "cita:turmas/logica/uc1.11---contas",
  ])
})

test("pasta mostra o conteúdo abaixo", () => {
  assert.deepEqual(zona("turmas/logica/index", "abaixo"), [
    "conteudo:turmas/logica/uc1.9---funcoes",
    "conteudo:turmas/logica/uc1.10---saldo",
    "conteudo:turmas/logica/uc1.11---contas",
  ])
})

test("nota sem links ainda mostra a pasta e as irmãs", () => {
  assert.deepEqual(zona("notas/sozinha", "acima"), ["pasta:index"])
  assert.ok(zona("notas/sozinha", "direita").includes("irma:notas/colab"))
})

test("links quebrados, para si mesma e páginas de tag ficam de fora", () => {
  const todas = Object.values(mapa.vizinhanca("turmas/logica/uc1.11---contas")).flat()
  assert.ok(todas.every((v) => mapa.existe(v.slug) && v.slug !== "turmas/logica/uc1.11---contas"))
  assert.equal(mapa.existe("tags/python"), false)
})

const comBussola = criarMapa({
  ...indice,
  "notas/para": {
    ...nota("PARA", ["notas/metodos", "notas/zettel", "notas/jd", "notas/python"]),
    bussola: {
      acima: [{ slug: "notas/metodos", motivo: "que compara os métodos" }],
      esquerda: [{ slug: "notas/jd", motivo: "que também limita" }],
      direita: [
        { slug: "notas/zettel", motivo: "porque uma ideia não cabe em pasta" },
        { slug: "nao-existe", motivo: "rascunho" },
      ],
    },
  },
  "notas/metodos": nota("Métodos", ["notas/para"]),
  "notas/zettel": nota("Zettel", ["notas/para"]),
  "notas/jd": nota("JD", ["notas/para"]),
  "notas/python": nota("Python", ["notas/para"]),
})
const lado = (slug, nome) =>
  comBussola.vizinhanca(slug)[nome].map((v) => `${v.papel}:${v.slug}${v.motivo ? "!" : ""}`)

test("a bússola separa apoio e contraponto, e a lateral só mostra o que foi declarado", () => {
  assert.deepEqual(lado("notas/para", "acima"), ["pasta:index", "bussola:notas/metodos!"])
  assert.deepEqual(lado("notas/para", "esquerda"), ["bussola:notas/jd!"])
  assert.deepEqual(lado("notas/para", "direita"), ["bussola:notas/zettel!"])
  assert.deepEqual(lado("notas/para", "abaixo"), ["citada:notas/python"])
})

test("a ligação vale na volta, sem o motivo, que foi escrito na outra nota", () => {
  assert.deepEqual(lado("notas/metodos", "abaixo"), ["bussola:notas/para"])
  assert.deepEqual(lado("notas/jd", "esquerda"), ["bussola:notas/para"])
  assert.deepEqual(lado("notas/zettel", "direita"), ["contestada:notas/para"])
})

test("sem bússola, as laterais continuam com as mútuas e as irmãs", () => {
  assert.deepEqual(lado("notas/python", "esquerda"), ["mutua:notas/para"])
  assert.ok(lado("notas/python", "direita").includes("irma:notas/sozinha"))
})

test("nenhuma nota aparece em duas posições", () => {
  for (const slug of Object.keys(indice)) {
    const todas = Object.values(mapa.vizinhanca(slug))
      .flat()
      .map((v) => v.slug)
    assert.equal(new Set(todas).size, todas.length, slug)
  }
})
