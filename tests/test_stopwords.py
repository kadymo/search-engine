import unittest
from stopwords import StopWords, DEFAULT_STOPWORDS

class TestStopWords(unittest.TestCase):
    def setUp(self):
        self.sw = StopWords()

    def test_common_words_return_true(self):
        common_samples = ["de", "em", "para", "com", "que", "não", "se", "o", "a", "um", "uma"]
        for word in common_samples:
            self.assertTrue(self.sw.is_common(word), f"A palavra '{word}' deveria ser considerada stopword.")

    def test_case_insensitivity(self):
        self.assertTrue(self.sw.is_common("DE"))
        self.assertTrue(self.sw.is_common("Para"))
        self.assertTrue(self.sw.is_common("NÃO"))
        self.assertTrue(self.sw.is_common("QuE"))

    def test_domain_words_return_false(self):
        domain_samples = ["matrícula", "tese", "graduação", "artigo", "aluno", "prazo", "recurso", "disciplina"]
        for word in domain_samples:
            self.assertFalse(self.sw.is_common(word), f"A palavra de domínio '{word}' NÃO deveria ser stopword.")

    def test_empty_or_whitespace_returns_false(self):
        self.assertFalse(self.sw.is_common(""))
        self.assertFalse(self.sw.is_common("   "))

    def test_contains_operator_and_len(self):
        self.assertIn("de", self.sw)
        self.assertNotIn("matrícula", self.sw)
        self.assertGreater(len(self.sw), 50)

    def test_custom_stopwords_initialization(self):
        custom_list = ["custom1", "custom2", "palavra"]
        custom_sw = StopWords(custom_words=custom_list)
        self.assertEqual(len(custom_sw), 3)
        self.assertTrue(custom_sw.is_common("custom1"))
        self.assertTrue(custom_sw.is_common("PALAVRA"))
        self.assertFalse(custom_sw.is_common("de"))

if __name__ == "__main__":
    unittest.main()
