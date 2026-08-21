import sys
import time
from pathlib import Path
from typing import Callable

# Garante que os módulos da raiz do projeto sejam encontrados
BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR))

from hash_table.hash_table import HashMap, HashSet
from regulation_loader import RegulationLoader
from stopwords import StopWords
from inverted_index import InvertedIndex
from query_processor import QueryProcessor
from searcher import Searcher
from search_result import SearchResult


def criterio_de_ordenacao(resultado: SearchResult):
    """
    Define a ordem dos resultados:
    1. Maior pontuação primeiro (-resultado.score)
    2. Menor número de artigo para desempate (resultado.article.number)
    """
    return (-resultado.score, resultado.article.number)


def brute_force_search(
    query_terms: list[str], 
    articles: HashMap, 
    threshold: float = 0.5
) -> list[SearchResult]:
    """Realiza a busca varrendo todos os artigos linearmente (O(N * M))."""
    if not query_terms:
        return []

    unique_terms = []
    seen = HashSet()
    for term in query_terms:
        if term and seen.add(term):
            unique_terms.append(term)

    total_terms = len(unique_terms)
    if total_terms == 0:
        return []

    results = []
    for article in articles.values():
        article_tokens = HashSet()
        for token in article.tokens():
            article_tokens.add(token)

        matches = sum(1 for term in unique_terms if term in article_tokens)
        score = matches / total_terms
        if score >= threshold:
            results.append(SearchResult(article=article, score=score))

    results.sort(key=criterio_de_ordenacao)
    return results


def measure_execution_time(
    search_fn: Callable[[list[str], HashMap], list[SearchResult]],
    queries: list[str],
    processor: QueryProcessor,
    articles: HashMap,
    iterations: int = 100
) -> float:
    """Mede e retorna o tempo total gasto para executar uma estratégia de busca."""
    start_time = time.perf_counter()
    for _ in range(iterations):
        for q in queries:
            terms = processor.process(q)
            _ = search_fn(terms, articles)
    end_time = time.perf_counter()
    
    return end_time - start_time


def run_benchmark():
    file_path = BASE_DIR / "regulation" / "general-regulation-pt.txt"

    try:
        articles = RegulationLoader.load(str(file_path))
    except Exception as e:
        print(f"Não foi possível carregar '{file_path}' para o benchmark: {e}")
        return

    stopwords = StopWords()
    processor = QueryProcessor(stopwords)
    index = InvertedIndex()
    index.build(articles, stopwords)
    searcher = Searcher(index)

    queries = [
        "direitos dos associados",
        "penalidades e advertências",
        "reunião extraordinária do conselho",
        "taxa de matrícula e mensalidade",
        "eleições da diretoria executiva"
    ]

    iterations = 100
    print(f"=== BENCHMARK DE DESEMPENHO ({len(articles)} artigos | {iterations} execuções por consulta) ===")

    total_bf = measure_execution_time(brute_force_search, queries, processor, articles, iterations)
    total_idx = measure_execution_time(searcher.search, queries, processor, articles, iterations)

    print(f"Tempo Força Bruta:        {total_bf:.6f} segundos")
    print(f"Tempo Índice Invertido:   {total_idx:.6f} segundos")

    if total_idx > 0:
        speedup = total_bf / total_idx
        print(f"Ganho de Desempenho:      {speedup:.2f}x mais rápido")


if __name__ == "__main__":
    run_benchmark()