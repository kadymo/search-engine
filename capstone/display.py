from search_result import SearchResult

def display_results(results: list[SearchResult]) -> str:
    """
    Formata e exibe os resultados da busca no terminal.

    Args:
        results (list[SearchResult]): Lista de objetos SearchResult contendo
                                      o artigo e a pontuação de relevância.

    Returns:
        str: A string formatada gerada para facilitar a validação em testes unitários.
    """
    # Verifica se a lista de resultados está vazia
    if not results:
        message = "Nenhum resultado encontrado para a consulta informada."
        print(message)
        return message

    lines = []
    # Percorre cada objeto SearchResult retornado pela busca
    for result in results:
        # Acessa diretamente a referência ao objeto Article contido dentro do SearchResult
        art = result.article
        
        # Converte a pontuação (que vem de 0.0 a 1.0) para porcentagem
        score_percentage = result.score * 100
        
        # Monta a representação visual do resultado usando os campos do artigo e a pontuação
        line = (
            f"Artigo: {art.number} | Seção: {art.section_title} | Pontuação: {score_percentage:.1f}%\n"
            f"Trecho: {art.text}\n"
            f"{'-' * 60}"
        )
        lines.append(line)

    # Junta todas as linhas formatadas separando por uma quebra de linha
    output = "\n".join(lines)
    
    # Imprime os resultados formatados no console
    print(output)
    
    # Retorna a string final formatada para permitir os testes de validação
    return output