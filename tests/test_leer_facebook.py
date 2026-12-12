import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
import leer_facebook as lf

HTML_OK = """<html><head><title>Pagina | Facebook</title>
<meta property="og:title" content="Café de Sevilla &amp; plátano">
<meta property="og:description" content="Publicación pública de prueba">
<meta property="og:image" content="https://scontent.example.net/foto.jpg?token=secreto">
</head><body>
<a href="https://github.com/iglm/turbovec?token=abc">repo</a>
<a href="https://www.facebook.com/otra">interno</a>
<a href="http://127.0.0.1/admin">lan</a>
<a href="https://usuario:clave@ejemplo.com/x">credenciales</a>
</body></html>"""

HTML_LOGIN = """<html><head><title>Log into Facebook</title></head><body></body></html>"""


class TestCanonizar(unittest.TestCase):
    def test_quita_rastreo_y_conserva_id(self):
        u = lf.canonizar("https://www.facebook.com/story.php?story_fbid=123&id=456&fbclid=xyz&__tn__=R")
        self.assertEqual(u, "https://www.facebook.com/story.php?story_fbid=123&id=456")

    def test_rechaza_host_ajeno(self):
        with self.assertRaises(lf.ErrorCompanion):
            lf.canonizar("https://ejemplo.com/facebook.com/posts/1")

    def test_rechaza_http_y_credenciales(self):
        with self.assertRaises(lf.ErrorCompanion):
            lf.canonizar("http://www.facebook.com/posts/1")
        with self.assertRaises(lf.ErrorCompanion):
            lf.canonizar("https://u:c@www.facebook.com/posts/1")

    def test_clasifica(self):
        self.assertEqual(lf.clasificar("https://www.facebook.com/reel/123"), "reel")
        self.assertEqual(lf.clasificar("https://fb.watch/abc"), "pagina_o_publicacion")


class TestExtraer(unittest.TestCase):
    def test_opengraph_y_enlaces_limpios(self):
        r = lf.extraer(HTML_OK, "https://www.facebook.com/posts/1")
        self.assertTrue(r["leido"])
        self.assertEqual(r["titulo"], "Café de Sevilla & plátano")
        self.assertIn("https://github.com/iglm/turbovec", r["enlaces_externos"])
        self.assertNotIn("token", r["imagen"])
        joined = " ".join(r["enlaces_externos"])
        self.assertNotIn("127.0.0.1", joined)
        self.assertNotIn("clave", joined)

    def test_muro_login_no_leido(self):
        r = lf.extraer(HTML_LOGIN, "https://www.facebook.com/posts/1")
        self.assertFalse(r["leido"])
        self.assertIn("muro de login", r["motivo"])

    def test_sin_metadatos_no_leido(self):
        r = lf.extraer("<html><body>hola</body></html>", "https://www.facebook.com/posts/1")
        self.assertFalse(r["leido"])


class TestRegistro(unittest.TestCase):
    def test_registra_y_marca_repetida(self):
        with tempfile.TemporaryDirectory() as d:
            reg = Path(d) / "lecturas.jsonl"
            r = {"url": "https://www.facebook.com/posts/1", "tipo": "publicacion",
                 "leido": True, "titulo": "x", "enlaces_externos": []}
            self.assertFalse(lf.registrar(r, reg))
            self.assertTrue(lf.registrar(r, reg))
            self.assertEqual(oct(reg.stat().st_mode)[-3:], "600")

    def test_rechaza_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            destino = Path(d) / "destino.jsonl"
            destino.touch()
            enlace = Path(d) / "lecturas.jsonl"
            enlace.symlink_to(destino)
            with self.assertRaises(lf.ErrorCompanion):
                lf.registrar({"url": "https://www.facebook.com/posts/1"}, enlace)


if __name__ == "__main__":
    unittest.main()
