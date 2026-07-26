from tree.AVL_Tree import AVLTree
from tree.TermNode import TermNode


def remover_pagina_do_sistema(numero_pagina, arvore_paginas, arvore_termos):
    #  Remove da árvore principal de páginas
    arvore_paginas.remove_iterative(numero_pagina)

    # Varre todos os termos e remove a página de suas subárvores
    termos_orfaos = []
    for no_termo in arvore_termos.in_order():
        termo = no_termo.key
        
        # Acessa a árvore de páginas usando a propriedade do TermNode ou .value
        subarvore_paginas = no_termo.paginas_tree

        # Remove a página da subárvore do termo
        subarvore_paginas.remove_iterative(numero_pagina)

        if subarvore_paginas.search(numero_pagina) is not None:
            subarvore_paginas.remove_iterative(numero_pagina)

        # Se a subárvore ficou vazia (root é None), o termo não tem mais páginas
        if subarvore_paginas.root is None:
            termos_orfaos.append(termo)

    # Remove da árvore de termos aqueles que ficaram sem nenhuma página
    for termo in termos_orfaos:
        print(f"O termo '{termo}' foi removido do índice (só existia na pág {numero_pagina}).")
        arvore_termos.remove_iterative(termo)


def exibir_indice(arvore_termos):
    print("\n--- ÍNDICE ATUALIZADO ---")
    for no_termo in arvore_termos.in_order():
        termo = no_termo.key
        # Pega a árvore de páginas pelo campo especializado paginas_tree
        arvore_pag = no_termo.paginas_tree
        lista_paginas = [no_pag.key for no_pag in arvore_pag.in_order()]
        print(f" {termo:<20} | Páginas: {lista_paginas}")


def main():
    # =====================================================================
    #  CRIAÇÃO DAS PÁGINAS BASE (5, 10, 15, 20, 25, 30)
    # =====================================================================
    print("=== POPULANDO ÁRVORE PRINCIPAL DE PÁGINAS ===")
    arvore_paginas = AVLTree()

    paginas_base = [5, 10, 15, 20, 25, 30]
    secoes_livro = {
        5: "Introdução às Estruturas de Dados",
        10: "Ponteiros e Memória",
        15: "Árvores Binárias de Busca",
        20: "Balanceamento AVL",
        25: "Algoritmos de Busca",
        30: "Complexidade e Grafos"
    }

    for pag in paginas_base:
        arvore_paginas.insert(pag, secoes_livro[pag])

    paginas_iniciais = [no.key for no in arvore_paginas.in_order()]
    print("Páginas ativas no livro:", paginas_iniciais)


    # =====================================================================
    #  POPULANDO A ÁRVORE DE TERMOS (USANDO TermNode)
    # =====================================================================
    print("\n" + "="*60)
    print("=== POPULANDO A ÁRVORE DE TERMOS (TermNode) ===")
    arvore_termos = AVLTree()

    dados_indice = [
        ("Estrutura de Dados", 5),
        ("Ponteiro", 5),
        ("Ponteiro", 10),
        ("Árvore AVL", 15),
        ("Árvore AVL", 20),      # usa a pág 20
        ("Balanceamento", 20),    # usa a pág 20
        ("Algoritmos", 25),
        ("Recursão", 25),
        ("Complexidade", 30),
        ("Grafo", 30),
        ("Algoritmos", 30)
    ]

    for termo, pagina in dados_indice:
        no_termo = arvore_termos.search(termo)
        secao = secoes_livro[pagina]

        if no_termo is not None:
            # Termo já existe: insere na subárvore de páginas dele (paginas_tree)
            no_termo.paginas_tree.insert(pagina, secao)
        else:
            # Termo novo: Instancia o TermNode (cria a árvore de páginas VAZIA no __init__)
            novo_no_termo = TermNode(termo)
            # Insere a primeira página na árvore de páginas recém-criada
            novo_no_termo.paginas_tree.insert(pagina, secao)
            
            # Insere o nó do termo completo na árvore de termos
            arvore_termos.insert(novo_no_termo, novo_no_termo.paginas_tree)

    exibir_indice(arvore_termos)


    # =====================================================================
    #  REMOÇÃO (APAGANDO A PÁGINA 20)
    # =====================================================================
    print("\n" + "="*60)
    print("=== TESTE DE EXCLUSÃO EM CASCATA DA PÁGINA 20 ===")

    # Executa a remoção sincronizada
    remover_pagina_do_sistema(20, arvore_paginas, arvore_termos)

    # Verificação 1: Árvore principal de páginas
    paginas_restantes = [no.key for no in arvore_paginas.in_order()]
    print(f"\nLista oficial de páginas do livro após remoção: {paginas_restantes}")

    # Verificação 2: Estado atual do Índice Remissivo
    exibir_indice(arvore_termos)


if __name__ == "__main__":
    main()