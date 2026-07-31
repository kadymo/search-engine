import sys
from BookIndex import BookIndex
from utils.file_functions import export_index_to_file, import_index_from_file

def menu_adicionar_termo(index: BookIndex):
    termo = input("\nDigite o nome do termo: ").strip()
    if not termo:
        print("Erro: O termo não pode ser vazio.")
        return

    try:
        pagina = int(input("Digite o número da página relacionada: "))
        index.insert_page(termo, pagina)
        print(f"-> Termo '{termo}' adicionado na página {pagina} com sucesso!")
    except ValueError:
        print("Erro: A página deve ser um número inteiro.")


def menu_atualizar_termo(index: BookIndex):
    termo_antigo = input("\nDigite o termo que deseja atualizar: ").strip()
    no_termo = index.ht_terms.search(termo_antigo)

    if not no_termo:
        print(f"Erro: O termo '{termo_antigo}' não foi encontrado no índice.")
        return

    print("\n--- Opções de Atualização ---")
    print("1. Renomear termo")
    print("2. Adicionar nova página ao termo")
    print("3. Apagar termo")
    opcao = input("Escolha uma opção (1-3): ").strip()

    match opcao:
        case "1":
            novo_nome = input("Digite o novo nome para o termo: ").strip()
            if not novo_nome:
                print("Erro: O novo nome não pode ser vazio.")
                return
            
            if index.rename_term(termo_antigo, novo_nome):
                print(f"-> Termo renomeado de '{termo_antigo}' para '{novo_nome}' com sucesso!")
            else:
                print(f"Erro: Não foi possível renomear (o termo '{novo_nome}' já pode existir).")

        case "2":
            try:
                nova_pagina = int(input(f"Digite a nova página para '{termo_antigo}': "))
                index.insert_page(termo_antigo, nova_pagina)
                print(f"-> Página {nova_pagina} adicionada ao termo '{termo_antigo}'.")
            except ValueError:
                print("Erro: A página deve ser um número inteiro.")

        case "3":
            confirmacao = input(f"Tem certeza que deseja apagar o termo '{termo_antigo}'? (s/n): ").strip().lower()
            if confirmacao == 's':
                if index.remove_term(termo_antigo):
                    print(f"-> Termo '{termo_antigo}' removido com sucesso!")
                else:
                    print(f"Erro: Falha ao remover o termo '{termo_antigo}'.")
            else:
                print("Operação cancelada.")
                
        case _:
            print("Opção inválida.")


def menu_imprimir_indice(index: BookIndex):
    print("\n" + "="*40)
    print("         ÍNDICE REMISSIVO ATUAL")
    print("="*40)
    index.display_index()


def menu_termo_mais_frequente(index: BookIndex):
    resultado = index.get_most_frequent_term()
    if resultado:
        no_termo, total_paginas = resultado
        paginas = [p_node.key for p_node in no_termo.tree_pages.in_order()]
        print(f"\n-> Termo mais frequente: '{no_termo.key}'")
        print(f"-> Ocorrências: {total_paginas} páginas ({paginas})")
    else:
        print("\nO índice está vazio ou nenhum termo possui páginas.")


def menu_buscar_termo(index: BookIndex):
    termo = input("\nDigite o termo que deseja buscar: ").strip()
    no_termo = index.ht_terms.search(termo)

    if no_termo:
        paginas = [p_node.key for p_node in no_termo.tree_pages.in_order()]
        faixa_formatada = index.format_page_ranges(paginas)
        print(f"\n-> Termo: '{no_termo.key}'")
        print(f"-> Páginas: {paginas}")
        print(f"-> Formato do índice: {faixa_formatada}")
    else:
        print(f"\nTermo '{termo}' não encontrado. Buscando por prefixo...")
        resultados = index.search_prefix(termo)
        if resultados:
            termos_encontrados = [no.key for no in resultados]
            print(f"-> Termos  existantes: {termos_encontrados}")
        else:
            print("-> Nenhum termo parecido encontrado.")


def menu_salvar_csv(index: BookIndex):
    caminho = input("\nDigite o caminho/nome do arquivo CSV ").strip()
    if not caminho:
        caminho = "indice.csv"

    if export_index_to_file(index, caminho):
        print(f"-> Índice salvo com sucesso em '{caminho}'.")


def menu_importar_csv() -> BookIndex:
    caminho = input("\nDigite o caminho/nome do arquivo CSV: ").strip()
    if not caminho:
        caminho = "indice.csv"

    novo_indice = import_index_from_file(caminho)
    print(f"-> Dados importados de '{caminho}'.")
    return novo_indice

def menu():
    index = BookIndex()

    while True:
        print("\n" + "="*35)
        print("         MENU DO ÍNDICE")
        print("="*35)
        print("1. Adicionar novo termo")
        print("2. Atualizar termo (renomear / adicionar página)")
        print("3. Imprimir índice no terminal")
        print("4. Termo mais frequente")
        print("5. Buscar termo")
        print("6. Salvar em arquivo CSV")
        print("7. Importar de arquivo CSV")
        print("0. Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        match opcao:
            case "1":
                menu_adicionar_termo(index)
            case "2":
                menu_atualizar_termo(index)
            case "3":
                menu_imprimir_indice(index)
            case "4":
                menu_termo_mais_frequente(index)
            case "5":
                menu_buscar_termo(index)
            case "6":
                menu_salvar_csv(index)
            case "7":
                index = menu_importar_csv()
            case "0":
                print("\nEncerrando o programa...")
                sys.exit()
            case _:
                print("\nOpção inválida! Tente novamente.")


def main():
    menu();

if __name__ == "__main__":
    main()