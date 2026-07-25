from tree.AVL_Tree import AVLTree


def remover_pagina_do_sistema(numero_pagina, arvore_paginas, arvore_termos):

    # Remove da árvore principal de páginas
    arvore_paginas.remove_iterative(numero_pagina)

    # Varre todos os termos e remove a página de suas subárvores
    termos_orfaos = []

    for no_termo in arvore_termos.in_order():
        termo = no_termo.key
        subarvore_paginas = no_termo.value

        # Remove a página da subárvore do termo
        subarvore_paginas.remove_iterative(numero_pagina)

        # Se a subárvore ficou vazia (root é None), o termo não tem mais páginas
        if subarvore_paginas.root is None:
            termos_orfaos.append(termo)

    # 3. Remove da árvore de termos aqueles que ficaram sem nenhuma página
    for termo in termos_orfaos:
        print(f"O termo '{termo}' foi removido do índice (só existia na pág {numero_pagina}).")
        arvore_termos.remove_iterative(termo)


def exibir_indice(arvore_termos):
    """Função auxiliar para imprimir o Índice Remissivo formatado."""
    print("\n--- ÍNDICE ATUALIZADO ---")
    for no_termo in arvore_termos.in_order():
        termo = no_termo.key
        arvore_pag = no_termo.value
        lista_paginas = [no_pag.key for no_pag in arvore_pag.in_order()]
        print(f"{termo:<20} | Páginas: {lista_paginas}")


def main():
    # CRIAÇÃO DAS PÁGINAS BASE (5, 10, 15, 20, 25, 30)
    # =====================================================================
    print("=== 1. POPULANDO ÁRVORE PRINCIPAL DE PÁGINAS ===")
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


    # 2. POPULANDO A ÁRVORE DE TERMOS 
    # =====================================================================
    print("\n" + "="*60)
    print("=== 2. POPULANDO A ÁRVORE DE TERMOS ===")
    arvore_termos = AVLTree()

    dados_indice = [
        ("Estrutura de Dados", 5),
        ("Ponteiro", 5),
        ("Ponteiro", 10),
        ("Árvore AVL", 15),
        ("Árvore AVL", 20),      #  usama pág 20
        ("Balanceamento", 20),    # usa a ppag 20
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
            # Termo já existe: insere na subárvore de páginas dele
            arvore_paginas_do_termo = no_termo.value
            arvore_paginas_do_termo.insert(pagina, secao)
        else:
            # Termo novo: cria a subárvore de páginas e vincula ao termo
            nova_arvore_paginas = AVLTree()
            nova_arvore_paginas.insert(pagina, secao)
            arvore_termos.insert(termo, nova_arvore_paginas)

    # Exibe o índice inicial
    exibir_indice(arvore_termos)


    # REMOÇÃO EM CASCATA (APAGANDO A PÁGINA 20)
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