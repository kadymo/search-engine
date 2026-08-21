
from article import Article
from search_result import SearchResult
from display import display_results

def test_display_no_results():
    """
    Testa o comportamento da função display_results quando a busca não retorna resultados.
    Garante que a mensagem apropriada é retornada caso a lista esteja vazia.
    """
    # Executa a exibição enviando uma lista vazia
    output = display_results([])
    
    # Assegura que o retorno bate exatamente com a mensagem de aviso esperada
    assert output == "Nenhum resultado encontrado para a consulta informada."

def test_display_with_results():
    """
    Testa o comportamento da função display_results ao receber uma lista com resultados.
    Verifica se a formatação contém todos os dados essenciais do artigo e a pontuação.
    """
    # Cria um objeto Article fictício para o teste
    art = Article(
        id=1,
        section_title="Da Organização",
        number="Art. 1º",
        text="O regulamento define as regras."
    )
    
    # Encapsula o artigo em um SearchResult com pontuação máxima
    res = SearchResult(article=art, score=1.0)
    
    # Executa a função passando o resultado em uma lista
    output = display_results([res])
    
    # Assegura que os principais campos do artigo e o score formatado estão presentes na saída
    assert "Art. 1º" in output
    assert "Da Organização" in output
    assert "100.0%" in output
    assert "O regulamento define as regras." in output