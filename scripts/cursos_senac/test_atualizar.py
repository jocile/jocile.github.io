"""Testes do atualizar.py, sem internet. Rodar: python -m unittest discover -s scripts/cursos_senac"""

import contextlib
import io
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import atualizar as a

FILTRO = """
<div class="filter__item"><input value="54"><label> Cadeia Criativa de Sobral </label></div>
<div class="filter__item"><input value="33"><label>Senac Sobral</label></div>
<div class="filter__item"><input value="9"><label>Senac Crato</label></div>"""


def cartao_psg(slug):
    return f"""<div class="opportunities__box"><h5>Operador de Caixa</h5>
<div class="opportunities__info"><p>08:30 -
 11:30</p></div><a href="https://x/oportunidade/{slug}/">Inscrições abertas</a></div>"""


def detalhe_psg(prazo):
    return f"""<small class="item-content__label">Data início:</small>
<p class="item-content__info">13/01/2099 ( 08:30 - 11:30 )</p>
<small class="item-content__label">Unidade:</small><p class="item-content__info">Cadeia Criativa de Sobral</p>
<div class="tab-header-item">Prazo para inscrição</div><div class="tab-content-item">Até {prazo}</div>
<div class="tab-header-item">Idade mínima</div><div class="tab-content-item">Idade mínima de 16 anos</div>"""


PAGOS = """<div class="listing-item"><a class="content__title" href="https://x/produto/optica/">
<h3>TÉCNICO EM ÓPTICA - SOBRAL - NOITE - 2027.12.1 - MÓDULO I*</h3></a></div>"""
DETALHE_PAGO = """<div class="prices-payment">De: R$ 1.991,52 Por: R$ 995,76 Até 12x de R$ 82,98</div>
<small class="item-content__label">Horário:</small><p class="item-content__info">18:30 às 21:30</p>
<div class="tab-header-item">Período</div><div class="tab-content-item">18/01/99 a 24/03/99 – SEG TER</div>
<div class="tab-header-item">Requisitos</div>
<div class="tab-content-item">Idade mínima: 16 anos e Ensino Médio.</div>"""


class Funcoes(unittest.TestCase):
    def test_nome_curto(self):
        casos = {
            "INFORMÁTICA BÁSICA - SOBRAL - NOITE - 2027.12.4": "Informática Básica (noite)",
            "TÉCNICO EM ÓPTICA - SOBRAL - NOITE - 2027.12.1 - MÓDULO I*": "Técnico em Óptica (noite)",
            "ALFAIATARIA FEMININA (MODELAGEM E COSTURA) - 2027.12.5": "Alfaiataria Feminina (Modelagem e Costura)",
            "2027.12.18 – Penteados": "Penteados",
            "Desenvolvedor Fullstack": "Desenvolvedor Fullstack",
        }
        for titulo, esperado in casos.items():
            self.assertEqual(a.nome_curto(titulo), esperado)

    def test_preco_com_e_sem_desconto(self):
        self.assertEqual(a.ler_preco("De: R$ 605,00 Por: R$ 423,50 Até 10x de R$ 42,35"), "R$ 423,50")
        self.assertEqual(a.ler_preco("Total: R$ 1.265,00 Até 6x de R$ 44,17"), "R$ 1.265,00")

    def test_datas_no_lugar_dos_dias(self):
        dados = a.ler_detalhes(detalhe_psg("13/01/2099")) | {"periodicidade": "10/01/2099 a 20/01/2099"}
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            curso = a.montar_psg({"titulo": "X", "url": "u", "horario": "08:00 - 12:00"}, dados)
        self.assertEqual((curso["dias"], curso["horario"]), ("", "08:00 às 12:00"))
        self.assertIn("13/01 ou 10/01", saida.getvalue())

    def test_sugestao_so_de_curso_aberto(self):
        def curso(nome, preco=""):
            tipo = "pago" if preco else "psg"
            return {"nome": nome, "url": "https://x/" + nome[0], "carga": "66", "preco": preco, "tipo": tipo}

        regras = [
            {"de": "TI", "para": "Fechado", "frase": "Outro:"},
            {"de": "TI", "para": "Básica", "frase": "Mais curto:"},
            {"de": "TI", "para": "Web", "frase": "Mesma área:"},
            {"de": "Básica", "para": "TI", "frase": "Mais completo:"},
        ]
        ti, noite, tarde = curso("TI"), curso("Básica (noite)", "R$ 9"), curso("Básica (tarde)", "R$ 9")
        todos = [ti, noite, tarde, curso("Web")]
        self.assertEqual(a.sugerir(ti, todos, regras), r"💡 Mais curto: [[#Cursos pagos\|Básica]], 66h")
        self.assertEqual(a.sugerir(noite, todos, regras), "💡 Mais completo: [TI](https://x/T), 66h, gratuito")
        self.assertEqual(a.sugerir(ti, [ti], regras), "")
        self.assertEqual(a.avisar_sem_sugestao([], todos, regras), ["? curso novo sem sugestão: Web"])

    def test_trilha_destaca_abertos(self):
        trilha = {
            "inicio": "Básica",
            "caminhos": [{"titulo": "TI", "etapas": [["Suporte"], ["Web", "Full"]]}],
            "cursos": {
                "Básica": {"busca": "básica", "carga": "66h", "nota": "turmas/b"},
                "Suporte": {"busca": "suporte", "nota": "turmas/s"},
                "Web": {"busca": "web", "nota": "turmas/w"},
                "Full": {"busca": "full", "nao_ministrei": True},
            },
        }
        basica = {"nome": "Informática Básica (noite)", "url": "https://x/n", "tipo": "pago", "minha": True}
        tarde = {"nome": "Informática Básica (tarde)", "url": "https://x/t", "tipo": "pago"}
        cursos = [basica, tarde, {"nome": "Suporte", "url": "https://x/s", "tipo": "psg"}]
        texto = a.montar_trilha(trilha, cursos)
        self.assertIn(
            "> 1. **Básica**<br>66h · turma da noite com o professor Jocilé **[[#Cursos pagos|Ver turmas]]**", texto
        )
        self.assertIn("> [!trilha]+ TI *2 etapas · 1 aberta*\n> 2. **Suporte**<br> **[Inscrição](https://x/s)**", texto)
        self.assertIn("> 3. Escolha um:\n>     - **Web**<br> [[turmas/w|Ver material]]", texto)
        self.assertIn(r"**Full\***<br>sem turma agora", texto)
        self.assertIn("[!trilha]- TI *2 etapas*", a.montar_trilha(trilha, [basica]))
        self.assertEqual(a.montar_trilha({}, cursos), "")

    def test_trilha_real_aponta_para_notas_existentes(self):
        trilha = a.json.loads((Path(a.__file__).parent / "trilha.json").read_text("utf-8"))
        usados = {n for c in trilha["caminhos"] for e in c["etapas"] for n in e} | {trilha["inicio"]}
        self.assertEqual(usados, set(trilha["cursos"]))
        conteudo = Path(a.__file__).parents[2] / "content"
        for dados in trilha["cursos"].values():
            if "nota" in dados:
                self.assertTrue((conteudo / f"{dados['nota']}.md").exists(), dados["nota"])

    def test_textos_curtos(self):
        casos = {
            "Segunda a sexta": "seg a sex",
            "seg ter qua qui": "seg a qui",
            "seg qua sex": "seg, qua e sex",
            "sábado": "sáb",
            "a combinar": "a combinar",
            "": "",
        }
        for texto, esperado in casos.items():
            self.assertEqual(a.dias_curtos(texto), esperado)
        self.assertEqual(a.periodo({"inicio": "2027-01-11", "fim": "2027-03-25"}), "11/01 a 25/03/2027")
        self.assertEqual(a.periodo({"inicio": "2027-01-18", "fim": "2028-03-24"}), "18/01/2027 a 24/03/2028")

    def test_unidades_novas(self):
        avisos = a.avisar_unidades(["Senac Sobral"], a.ler_unidades(FILTRO))
        self.assertIn("Cadeia Criativa de Sobral (incluída)", avisos[0])
        self.assertIn("Senac Crato (fica em Sobral?", avisos[1])

    def test_nota_escapa_cifrao(self):
        curso = a.montar_pago({"titulo": "CAKE - 2027.1.1", "url": "u"}, a.ler_detalhes(DETALHE_PAGO))
        nota = a.montar_nota([curso], {}, [], {}, datetime(2026, 12, 25))
        self.assertIn(r"R\$ 995,76", nota)
        self.assertIn("Nenhuma turma com inscrição aberta", nota)


class Execucao(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.nota = Path(pasta.name) / "nota.md"
        self.pedidos = []
        self.paginas = {
            a.URL_PSG: FILTRO,
            a.URL_FILTRO: cartao_psg("aberta") + cartao_psg("vencida"),
            a.URL_PAGOS: PAGOS,
            "https://x/oportunidade/aberta/": detalhe_psg("13/01/2099"),
            "https://x/oportunidade/vencida/": detalhe_psg("15/12/2020"),
            "https://x/produto/optica/": DETALHE_PAGO,
        }
        for nome, valor in {
            "NOTA": self.nota,
            "ESTADO": Path(pasta.name) / "estado.json",
            "IMAGENS": Path(pasta.name) / "imagens.json",
            "SUGESTOES": Path(pasta.name) / "sugestoes.json",
            "TRILHA": Path(pasta.name) / "trilha.json",
            "MINHAS": Path(pasta.name) / "minhas_turmas.json",
            "baixar": self.baixar,
        }.items():
            troca = mock.patch.object(a, nome, valor)
            troca.start()
            self.addCleanup(troca.stop)

    def baixar(self, url, dados=None):
        self.pedidos.append(dados)
        if url not in self.paginas:
            raise a.ErroColeta(f"fora do ar: {url}")
        return self.paginas[url]

    def rodar(self, *args):
        buffer = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with mock.patch.object(sys, "argv", ["atualizar.py", *args]), contextlib.redirect_stdout(buffer):
            codigo = a.main()
            buffer.flush()
        return codigo, buffer.buffer.getvalue().decode("utf-8")

    def test_grava_as_duas_unidades_e_tira_vencidos(self):
        codigo, saida = self.rodar()
        nota = self.nota.read_text("utf-8")
        self.assertEqual(codigo, 0)
        self.assertIn({"action": "_theme_filter_units", "units": "54,33"}, self.pedidos)
        self.assertIn("/aberta/", nota)
        self.assertNotIn("/vencida/", nota)
        self.assertIn("prazo encerrado em 15/12/2020", saida)
        self.assertIn("(módulo I)", nota)

    def test_falha_nao_altera_a_nota(self):
        self.nota.write_text("antiga", "utf-8")
        for url in list(self.paginas):
            pagina = self.paginas.pop(url)
            self.assertEqual(self.rodar()[0], 1, url)
            self.assertEqual(self.nota.read_text("utf-8"), "antiga")
            self.paginas[url] = pagina

    def test_lista_vazia_so_com_opcao(self):
        self.paginas[a.URL_FILTRO] = "0"
        self.assertEqual(self.rodar()[0], 1)
        self.assertEqual(self.rodar("--aceitar-vazio")[0], 0)

    def test_edicao_manual_bloqueia(self):
        self.rodar()
        texto = self.nota.read_text("utf-8")
        self.nota.write_text(texto.replace("title: Cursos", 'title: "Cursos'), "utf-8")
        self.assertEqual(self.rodar()[0], 0)
        self.nota.write_text(texto + "\nminha anotação\n", "utf-8")
        self.assertEqual(self.rodar()[0], 1)
        self.assertEqual(self.rodar("--sobrescrever")[0], 0)

    def test_simular_nao_grava(self):
        self.assertEqual(self.rodar("--simular")[0], 0)
        self.assertFalse(self.nota.exists())

    def test_selo_so_na_turma_marcada(self):
        a.TRILHA.write_text(
            '{"inicio": "O", "caminhos": [], "cursos": {"O": {"busca": "óptica"}, '
            '"C": {"busca": "caixa", "nao_ministrei": true}}}',
            "utf-8",
        )
        saida = self.rodar()[1]
        self.assertIn("? a turma é sua? Técnico em Óptica (noite): optica", saida)
        self.assertNotIn("a turma é sua? Operador", saida)
        self.assertNotIn(a.SELO, self.nota.read_text("utf-8"))
        a.MINHAS.write_text('{"optica": true, "aberta": false}', "utf-8")
        self.assertNotIn("a turma é sua?", self.rodar()[1])
        nota = self.nota.read_text("utf-8")
        self.assertIn(f"(https://x/produto/optica/)<br>{a.SELO}", nota)
        self.assertNotIn(f"(https://x/oportunidade/aberta/)<br>{a.SELO}", nota)
        self.assertLess(nota.index("## Cursos pagos"), nota.index("## Trilha"))

    def test_mostra_mudanca_de_preco(self):
        self.rodar()
        self.paginas["https://x/produto/optica/"] = DETALHE_PAGO.replace("995,76", "1.991,52")
        self.assertIn("R$ 995,76 (módulo I) -> R$ 1.991,52", self.rodar()[1])


if __name__ == "__main__":
    unittest.main()
