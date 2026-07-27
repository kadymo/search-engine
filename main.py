from BookIndex import BookIndex

def main():
    index = BookIndex()

    # Exemplo do enunciado (PDF)
    dados_indice = [
        ("Arrays", 20),
        ("Arrays", 21),
        ("Arrays", 22),
        ("Binary search", 30),
        ("Arrays", 23),
        ("Binary search tree", 40),
        ("Binary search tree", 45),
        ("Edges", 40),
        ("Edges", 53),
        ("Graph", 50),
        ("Nodes", 41)
    ]

    # Popula o índice utilizando insert_page
    for termo, pagina in dados_indice:
        index.insert_page(termo, pagina)

    # Exibe a estrutura da AVL de Termos
    print("\nTermos cadastrados no Índice (AVL):")
    for no_t in index.tree_terms.in_order():
        pags = [no_p.key for no_p in no_t.tree_pages.in_order()]
        print(f"  - {no_t.key:<22} | Páginas: {pags}")

    # Valida Hash 1:1
    print("\n INSTÂNCIA 1: HASH MAP DE TERMOS (1:1) ")
    termo_teste = "Arrays"
    no_encontrado = index.ht_terms.search(termo_teste)
    if no_encontrado:
        pags = [n.key for n in no_encontrado.tree_pages.in_order()]
        print(f"-> Busca por '{termo_teste}': Encontrado Nó com páginas {pags}")

    # Valida Hash 1:N
    print("\n INSTÂNCIA 2: HASH MAP DE PÁGINAS (1:N) ")
    pag_teste = 40
    termos_na_pag = index.ht_pages.search(pag_teste)
    if termos_na_pag:
        nomes_termos = [t.key for t in termos_na_pag]
        print(f"-> Busca por Página {pag_teste}: Ocorrências nos termos {nomes_termos}")

    # Busca por Prefixo
    print("\n ISSUE 7: BUSCA POR PREFIXO ")
    prefixo_teste = "bin"
    resultado_prefixo = index.search_prefix(prefixo_teste)
    termos_encontrados = [no.key for no in resultado_prefixo]
    print(f"-> Busca por prefixo '{prefixo_teste}': Encontrados -> {termos_encontrados}")

    # Termo Mais Frequente
    print("\n ISSUE 9: TERMO MAIS FREQUENTE ")
    termo_freq = index.get_most_frequent_term()
    if termo_freq:
        no_mais_freq, total_pags = termo_freq
        print(f"-> Termo com mais páginas: '{no_mais_freq.key}' ({total_pags} páginas)")


if __name__ == "__main__":
    main()

