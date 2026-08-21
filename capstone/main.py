import sys
from pathlib import Path
from regulation_loader import RegulationLoader
from stopwords import StopWords
from inverted_index import InvertedIndex
from query_processor import QueryProcessor
from searcher import Searcher
from display import display_results


def main():
    base_dir = Path(__file__).resolve().parent
    print("\n--- Selecione o regulamento que gostaria de utilizar ---")
    print("1. Regulamento geral em pt-br")
    print("2. Regulamento geral em espanhol")
    print("3. Regulamento em espanhol completo")
    opcao = input("Escolha uma opção (1-3): ").strip()
    match opcao:
        case "1":
            file_path = base_dir / "regulation" / "general-regulation-pt.txt"
        case "2":
            file_path = base_dir / "regulation" / "general-regulation-esp.txt"
        case "3":
            file_path = base_dir / "regulation" / "regulation-esp.txt"  
        case _:
            print("Opção inválida! Usando opção 1 por padrão.")
            file_path = base_dir / "regulation" / "general-regulation-pt.txt"


    print("Inicializando o sistema de busca...")

    # Tratamento de erro caso o regulamento não exista ou esteja incorreto
    try:
        articles = RegulationLoader.load(file_path)
    except (FileNotFoundError, ValueError) as e:
        print(f"Erro ao carregar o regulamento: {e}")
        sys.exit(1)

    # Inicializa as estruturas apenas uma vez no início do script
    stopwords = StopWords()
    index = InvertedIndex()
    index.build(articles, stopwords)

    processor = QueryProcessor(stopwords)
    searcher = Searcher(index)

    print("\nSistema pronto! Digite sua consulta (ou 'sair' para encerrar):\n")

    # Loop principal de interação
    while True:
        try:
            user_input = input("Busca> ").strip()

            # Se o usuário apenas pressionar Enter, ignora
            if not user_input:
                continue

            # Comando de saída
            if user_input.lower() in ("sair", "exit", "quit"):
                print("Encerrando o sistema...")
                break

            # Processa a consulta e busca os resultados sem recarregar os dados
            query_terms = processor.process(user_input)
            results = searcher.search(query_terms, articles)

            # Exibe os resultados no terminal
            display_results(results)
            print()

        except (KeyboardInterrupt, EOFError):
            print("\nEncerrando o sistema...")
            break


if __name__ == "__main__":
    main()