from hash_table.hash_table import HashSet
from stopwords import StopWords
from text_utils import tokenize


class QueryProcessor:
    """
    Processa consultas em linguagem natural, mantendo apenas os termos
    relevantes para a busca no regulamento.
    """

    def __init__(self, stopwords: StopWords = None):
        self._stopwords = stopwords if stopwords is not None else StopWords()

    def process(self, query: str) -> list[str]:
        """
        Tokeniza a consulta, remove stopwords e elimina termos repetidos.

        A ordem da primeira ocorrência de cada termo é preservada para manter
        o resultado determinístico.
        """
        terms = []
        seen = HashSet()

        for token in tokenize(query):
            if self._stopwords.is_common(token):
                continue

            if seen.add(token):
                terms.append(token)

        return terms

    def __repr__(self) -> str:
        return f"QueryProcessor(stopwords={len(self._stopwords)})"
