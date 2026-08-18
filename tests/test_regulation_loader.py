import os
import unittest
import tempfile
from regulation_loader import RegulationLoader
from hash_table.hash_table import HashMap
from article import Article

class TestRegulationLoader(unittest.TestCase):
    def setUp(self):
        self.fixture_path = os.path.join(
            os.path.dirname(__file__), "fixtures", "sample_regulation.txt"
        )

    def test_load_sample_fixture(self):
        articles = RegulationLoader.load(self.fixture_path)
        self.assertIsInstance(articles, HashMap)
        self.assertEqual(len(articles), 5)

        # Valida artigo 1
        art1 = articles[1]
        self.assertEqual(art1.id, 1)
        self.assertEqual(art1.number, "Art 1")
        self.assertEqual(art1.section_title, "DISPOSIÇÕES GERAIS")
        self.assertIn("normar os processos acadêmicos", art1.text)

        # Valida artigo 3 (segunda seção)
        art3 = articles[3]
        self.assertEqual(art3.id, 3)
        self.assertEqual(art3.number, "Art 3")
        self.assertEqual(art3.section_title, "DA TESE DE GRADUAÇÃO")
        self.assertIn("investigação científica original", art3.text)

        # Valida artigo 5
        art5 = articles[5]
        self.assertEqual(art5.id, 5)
        self.assertEqual(art5.number, "Art 5")
        self.assertEqual(art5.section_title, "DA TESE DE GRADUAÇÃO")

    def test_deterministic_ids(self):
        articles_run1 = RegulationLoader.load(self.fixture_path)
        articles_run2 = RegulationLoader.load(self.fixture_path)

        self.assertEqual(len(articles_run1), len(articles_run2))
        for key in articles_run1:
            self.assertEqual(articles_run1[key].id, articles_run2[key].id)
            self.assertEqual(articles_run1[key].number, articles_run2[key].number)
            self.assertEqual(articles_run1[key].text, articles_run2[key].text)

    def test_file_not_found_raises_error(self):
        non_existent = "regulation/caminho_inexistente_123.txt"
        with self.assertRaises(FileNotFoundError):
            RegulationLoader.load(non_existent)

    def test_empty_file_raises_value_error(self):
        with tempfile.NamedTemporaryFile("w+", delete=False, encoding="utf-8") as tmp:
            tmp.write("   \n\n  ")
            tmp_path = tmp.name

        try:
            with self.assertRaises(ValueError):
                RegulationLoader.load(tmp_path)
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    def test_malformed_file_raises_value_error(self):
        with tempfile.NamedTemporaryFile("w+", delete=False, encoding="utf-8") as tmp:
            tmp.write("Este texto não possui nenhum formato de artigo válido.")
            tmp_path = tmp.name

        try:
            with self.assertRaises(ValueError):
                RegulationLoader.load(tmp_path)
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    def test_integration_load_real_regulation(self):
        real_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "regulation", "general-regulation-pt.txt"
        )
        if os.path.exists(real_path):
            articles = RegulationLoader.load(real_path)
            self.assertGreater(len(articles), 0)
            art1 = articles[1]
            self.assertIsInstance(art1, Article)
            self.assertTrue(art1.number.startswith("Art"))

if __name__ == "__main__":
    unittest.main()
