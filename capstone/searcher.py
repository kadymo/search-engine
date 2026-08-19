from article import Article
from hash_table.hash_table import HashMap, HashSet
from inverted_index import InvertedIndex
from search_result import SearchResult


class Searcher:
    """
    Busca artigos no índice invertido e os ordena por relevância.
    """

    def __init__(self, inverted_index: InvertedIndex):
        self._inverted_index = inverted_index

    def search(
        self,
        query_terms: list[str],
        articles: HashMap,
        threshold: float = 0.5,
    ) -> list[SearchResult]:
        """
        Retorna os artigos que atendem ao limiar de termos encontrados.

        Cada termo distinto da consulta contribui no máximo uma vez para a
        pontuação de cada artigo.
        """
        unique_terms = self._unique_terms(query_terms)
        if not unique_terms:
            return []

        counts = HashMap()

        for word in unique_terms:
            postings = self._inverted_index.get_postings(word)
            for article_id in postings:
                counts[article_id] = counts.get(article_id, 0) + 1

        total_terms = len(unique_terms)
        results = []

        for article_id, count in counts.items():
            score = count / total_terms
            if score >= threshold:
                article = articles[article_id]
                results.append(SearchResult(article=article, score=score))

        results.sort(key=lambda result: (-result.score, result.article.number))
        return results

    @staticmethod
    def _unique_terms(query_terms: list[str]) -> list[str]:
        terms = []
        seen = HashSet()

        for word in query_terms:
            if not word:
                continue

            normalized_word = word.strip().lower()
            if normalized_word and seen.add(normalized_word):
                terms.append(normalized_word)

        return terms
