# Indice de Termos - Algoritmos 2

Este projeto implementa um indice dinamico de termos para ajudar Mitzi a registrar termos importantes de um livro e as paginas em que eles aparecem.

A solucao usa estruturas proprias de dados, combinando arvore AVL e tabela hash para manter o indice ordenado e permitir buscas e atualizacoes eficientes.

## Como executar

Requisito:

- Python 3

Comando:

```bash
python main.py
```

O arquivo `main.py` executa uma demonstracao com os dados da figura do enunciado, exibindo insercoes, buscas e o indice ordenado.

## Estrutura do projeto

- `BookIndex.py`: API principal do indice de termos.
- `main.py`: demonstracao do funcionamento atual.
- `tree/`: implementacao da arvore AVL, no generico e no de termo.
- `hash/`: implementacao da tabela hash com encadeamento.
- `utils/`: funcoes hash auxiliares.

## Funcionalidades atuais

- Insercao de termos.
- Insercao de paginas em termos.
- Busca de termos por prefixo.
- Consulta do termo mais frequente.
- Impressao do indice em ordem alfabetica.
- Formatacao de paginas consecutivas em intervalos.
- Remocao de termo do indice.
- Remocao de uma pagina de um termo.
- Remocao de uma pagina do livro inteiro.
- Renomeacao de termo mantendo suas paginas.

## Funcionalidades pendentes

- Carga inicial a partir de arquivo `.txt`.
- Entrada manual interativa completa.
- Salvamento do indice em arquivo.
- Carregamento de indice salvo.
- Testes automatizados.

## Documentacao completa

A documentacao tecnica, incluindo requisitos, arquitetura, operacoes, complexidade e plano de testes, esta na Wiki do projeto:

https://gitlab.com/jala-university1/cohort-4/PT.CSAL-351.GA.T2.26.M1/SB/equipe-a/-/wikis/Home
