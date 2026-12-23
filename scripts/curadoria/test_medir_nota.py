import unittest

from medir_nota import medir


class Medir(unittest.TestCase):
    def test_ignora_frontmatter_codigo_e_comentario(self):
        t = "---\ntitle: a b c\n---\num dois\n\n```python\nx = 1\n```\n<!-- a b -->\n%% c d %%\ntrês\n"
        self.assertEqual(medir(t)["visiveis"], 3)

    def test_callout_recolhido_so_conta_o_titulo(self):
        t = "um\n\n> [!info]- Título aqui\n> escondido escondido\n> > [!tip] dentro\n> > escondido\n\ndois\n"
        m = medir(t)
        self.assertEqual((m["visiveis"], m["recolhidas"]), (4, 4))

    def test_callout_aberto_conta_tudo(self):
        self.assertEqual(medir("> [!info] Título\n> um dois\n\n> [!tip]+ Outro\n> três\n")["visiveis"], 5)

    def test_link_conta_o_texto_e_nao_o_endereco(self):
        self.assertEqual(medir("[[pasta/nota com nome|texto curto]] [site](https://x.com/a) [[Nota]]\n")["visiveis"], 4)

    def test_conta_os_visuais(self):
        t = "![[a.png|200]]\n![b](c.png)\n```mermaid\nflowchart LR\n```\n<progress value=\"1\" max=\"2\"></progress>\n| a | b |\n| --- | --- |\n| 1 | 2 |\n"
        self.assertEqual(medir(t)["visuais"], 5)


if __name__ == "__main__":
    unittest.main()
