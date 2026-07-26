from tree.AVL_Tree import AVLTree
from tree.TermNode import TermNode
from hash.hashmap import HashMap
from utils.hash_functions import hash_string, hash_integer


def popular_sistema(dados_indice, secoes_livro, arvore_termos, arvore_paginas, ht_termos, ht_paginas):
    # Popula simultaneamente as Árvores AVL e as duas Tabelas Hash.
    
    for termo, pagina in dados_indice:
        secao = secoes_livro[pagina]
        arvore_paginas.insert(pagina, secao)
        no_termo = arvore_termos.search(termo)

        if no_termo is None:
            # Termo novo: cria o TermNode
            novo_no_termo = TermNode(termo)
            novo_no_termo.paginas_tree.insert(pagina, secao)
            
            # Insere na AVL de termos
            arvore_termos.insert(novo_no_termo, novo_no_termo.paginas_tree)
            no_termo = novo_no_termo
            
            # Instância Hash 1:1 -> Chave: Texto, Valor: Referência ao TermNode
            ht_termos.insert(termo, no_termo)
        else:
            # Termo existente: apenas insere a nova página na subárvore dele
            no_termo.paginas_tree.insert(pagina, secao)

        # Instância Hash 1:N -> Chave: Num Página, Valor: Lista de TermNodes
        lista_termos = ht_paginas.search(pagina)

        if lista_termos is None:
            ht_paginas.insert(pagina, [no_termo])
        else:
            if no_termo not in lista_termos:
                lista_termos.append(no_termo)


def exibir_estado_hashtables(ht_termos, ht_paginas):
    # Exibe o conteúdo das duas instâncias de Tabela Hash para validação.
  
    print(" INSTÂNCIA 1: HASH MAP DE TERMOS (1:1) ")
    print("Busca rápida O(1) de Termo -> TermNode")
    termo_teste = "Árvore AVL"
    no_encontrado = ht_termos.search(termo_teste)
    if no_encontrado:
        pags = [n.key for n in no_encontrado.paginas_tree.in_order()]
        print(f"-> Busca por '{termo_teste}': Encontrado Nó com páginas {pags}")


    print("  INSTÂNCIA 2: HASH MAP DE PÁGINAS (1:N) ")
    print("Busca rápida O(1) de Página -> Lista de TermNodes")
    pag_teste = 20
    termos_na_pag = ht_paginas.search(pag_teste)
    if termos_na_pag:
        nomes_termos = [t.key for t in termos_na_pag]
        print(f"-> Busca por Página {pag_teste}: Ocorrências nos termos {nomes_termos}")


def main():
    print("INICIALIZANDO ESTRUTURAS DE DADOS")

    # Estruturas em Árvore AVL
    arvore_paginas = AVLTree()
    arvore_termos = AVLTree()

    #  Instância 1 da Tabela Hash: Termo (str) -> TermNode (1:1)
    ht_termos = HashMap(size=31, hash_function=hash_string)

    #  Instância 2 da Tabela Hash: Página (int) -> Lista de TermNode (1:N)
    ht_paginas = HashMap(size=31, hash_function=hash_integer)

    # Dados de entrada
    secoes_livro = {
        5: "Introdução às Estruturas de Dados",
        10: "Ponteiros e Memória",
        15: "Árvores Binárias de Busca",
        20: "Balanceamento AVL",
        25: "Algoritmos de Busca",
        30: "Complexidade e Grafos"
    }

    dados_indice = [
        ("Estrutura de Dados", 5),
        ("Ponteiro", 5),
        ("Ponteiro", 10),
        ("Árvore AVL", 15),
        ("Árvore AVL", 20),
        ("Balanceamento", 20),
        ("Algoritmos", 25),
        ("Recursão", 25),
        ("Complexidade", 30),
        ("Grafo", 30),
        ("Algoritmos", 30)
    ]

    # Popula todas as estruturas
    popular_sistema(dados_indice, secoes_livro, arvore_termos, arvore_paginas, ht_termos, ht_paginas)

    # Exibe validações
    print("\nPáginas ativas no livro (AVL):", [no.key for no in arvore_paginas.in_order()])
    print("\nTermos cadastrados no Índice (AVL):")
    for no_t in arvore_termos.in_order():
        pags = [no_p.key for no_p in no_t.paginas_tree.in_order()]
        print(f"  - {no_t.key:<20} | Páginas: {pags}")

    # Exibe testes das Tabelas Hash
    exibir_estado_hashtables(ht_termos, ht_paginas)


if __name__ == "__main__":
    main()