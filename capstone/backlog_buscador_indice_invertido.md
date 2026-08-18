# Backlog — Buscador Inteligente do Regulamento (índice invertido, Python)

Mapeamento dos requisitos do projeto em issues implementáveis, seguindo a arquitetura discutida: `Article`, `StopWords`, `QueryProcessor`, `InvertedIndex`, `Searcher`, `SearchResult` e a estrutura de dados customizada em `hash_table.hash_table` (`HashMap` e `HashSet`).

Ordem sugerida de execução: **#1 → #2 → #3 → #4 → #5 → #6 → #7 → #8 → #9**. As issues #1–#3 podem ser feitas em paralelo por pessoas diferentes; #4 depende de #2 e #3; #5 depende de #4; #6 depende de #5; #7 depende de #6; #8 e #9 dependem de tudo.

---

## Issue #1 — Modelar a entidade `Article` e função `tokenize`

**Descrição**
Criar a classe que representa um artigo do regulamento, contendo os dados brutos e derivados necessários para indexação e exibição. Como `Article` é uma entidade de domínio, a lógica de processamento/normalização de texto fica isolada no módulo `text_utils.py` pela função `tokenize(text: str)`, e o método `Article.tokens()` apenas delega para essa função.

**Critérios de aceitação**
- [ ] Módulo `text_utils.py` com a função `tokenize(text: str) -> list[str]` (normalização em minúsculas, remoção de pontuação).
- [ ] Classe `@dataclass Article` com atributos: `id` (int, único), `section_title` (str), `number` (str, ex: "Art. 12"), `text` (str, texto completo original).
- [ ] Método `Article.tokens()` apenas invoca `tokenize(self.text)` e retorna a lista de palavras.
- [ ] `__repr__`/`__str__` legível para debug (ex: mostra número + primeiros 60 caracteres do texto).
- [ ] Testado com pelo menos 3 artigos de exemplo (incluindo um com pontuação incomum: aspas, parênteses, números).

**Passos base**
1. Criar o módulo `text_utils.py` e implementar a função `tokenize(text: str)`.
2. Definir `@dataclass Article` com os campos acima.
3. Implementar `Article.tokens()` chamando `tokenize(self.text)`.
4. Escrever testes unitários (`tests/test_article.py`) cobrindo a entidade e a função de tokenização.

---

## Issue #2 — Carregar e parsear o arquivo do regulamento

**Descrição**
Ler o arquivo bruto do regulamento em `/regulation` (formato estruturado com títulos `nTitulo` e artigos `Art <N>` delimitados por `#`) e transformá-lo em uma coleção de objetos `Article`, agrupados por título/seção. Executa uma única vez, na inicialização do sistema.

**Critérios de aceitação**
- [ ] Função/classe `RegulationLoader.load(file_path) -> HashMap[int, Article]` retorna uma tabela hash customizada (`HashMap`) indexada por `id`.
- [ ] Detecta corretamente os limites entre artigos (identificando títulos `nTitulo <N> ... #` e artigos `Art <N> ... #`) e associa cada artigo ao seu `section_title` correspondente.
- [ ] Lança erro claro e específico se o arquivo não existir (`FileNotFoundError`) ou estiver malformado/vazio (`ValueError`).
- [ ] `id`s são atribuídos de forma determinística (mesma entrada sempre gera os mesmos ids), para permitir testes reproduzíveis.
- [ ] Testado com um arquivo de regulamento de exemplo (fixture) contendo pelo menos 2 títulos e 5 artigos.

**Passos base**
1. Importar `HashMap` do módulo `hash_table.hash_table`.
2. Definir o formato de entrada esperado do arquivo (formato com títulos `nTitulo` e artigos `Art` delimitados por `#`).
3. Implementar parser sequencial: identificar cabeçalhos de título, depois artigos dentro de cada título.
4. Construir os objetos `Article` (Issue #1) e popular a tabela hash `id -> Article` utilizando `HashMap`.
5. Criar fixture de teste (`tests/fixtures/sample_regulation.txt`).
6. Escrever testes cobrindo: parsing correto, erro de arquivo ausente, erro de formato inválido.

---

## Issue #3 — Conjunto de palavras comuns (stopwords)

**Descrição**
Estrutura para armazenar e consultar rapidamente o conjunto de palavras comuns (conectivos, pronomes, artigos) a serem descartadas no processamento de consultas e na indexação. A lista de stopwords é definida diretamente no código.

**Critérios de aceitação**
- [ ] Classe `StopWords` expõe um `HashSet[str]` (classe customizada em `hash_table.hash_table`) inicializado uma única vez.
- [ ] Método `StopWords.is_common(word: str) -> bool` em O(1) médio.
- [ ] Lista de stopwords em português definida, cobrindo pelo menos os exemplos citados no enunciado original (conectivo, pronomes, artigos, preposições comuns).
- [ ] Testado: palavras conhecidas como comuns retornam `True`; palavras de domínio (ex: "matrícula") retornam `False`.

**Passos base**
1. Importar `HashSet` do módulo `hash_table.hash_table`.
2. Definir a coleção inicial de stopwords em português diretamente no código.
3. Implementar a classe `StopWords` populando o `HashSet` com essa coleção.
4. Implementar `is_common()` usando `word in self._stopwords`.
5. Escrever testes unitários.


---

## Issue #4 — `QueryProcessor`: tokenização e filtro de consulta

**Descrição**
Receber a consulta em linguagem natural do usuário e transformá-la na lista de palavras específicas (sem stopwords, normalizadas), pronta para ser usada na busca.

**Critérios de aceitação**
- [ ] Método `QueryProcessor.process(query: str) -> list[str]` retorna as palavras específicas (`query_terms`), sem duplicatas (usar `HashSet` internamente ou deduplicar na saída).
- [ ] Reutiliza a função de tokenização `tokenize()` do módulo `text_utils.py` (Issue #1), sem duplicar lógica de tokenização.
- [ ] Usa `StopWords` (Issue #3) para filtrar as palavras comuns.
- [ ] Consulta vazia ou só com stopwords retorna lista vazia sem lançar erro.
- [ ] Testado com a consulta de exemplo do enunciado ("Que acontece se eu não pagar a matrícula em dia?") e ao menos 2 outras consultas variadas.

**Passos base**
1. Reutilizar a função `tokenize()` de `text_utils.py`.
2. Implementar `process()`: tokenizar via `tokenize()` → filtrar stopwords via `StopWords.is_common()` → deduplicar via `HashSet`.
3. Escrever testes unitários, incluindo casos de borda (consulta vazia, só pontuação, só stopwords).

---

## Issue #5 — Construir o `InvertedIndex` (com remoção de stopwords)

**Descrição**
Estrutura central da solução: mapear cada palavra relevante do vocabulário do regulamento para o conjunto de artigos onde ela ocorre. Construída uma única vez, a partir da coleção de `Article` (Issue #2) e descarte obrigatório de **stopwords** durante a indexação.

**Critérios de aceitação**
- [ ] Classe `InvertedIndex` com atributo interno `HashMap[str, HashSet[int]]` (ex: `self._postings`).
- [ ] Método `build(articles: HashMap[int, Article], stopwords: StopWords) -> None` popula o índice iterando os tokens de cada artigo (via `article.tokens()`) e **removendo as stopwords** (`stopwords.is_common(token)`). Termos comuns não são inseridos no índice.
- [ ] Método `get_postings(word: str) -> HashSet[int]` retorna o posting set (ou `HashSet()` vazio se o termo não existe — nunca `KeyError`).
- [ ] Índice é construído em uma única passada pelos artigos.
- [ ] Testado: termo relevante presente retorna o conjunto correto de ids; termo ausente ou stopword retorna conjunto vazio; termo presente em múltiplos artigos retorna todos eles.

**Passos base**
1. Importar `HashMap` e `HashSet` do módulo `hash_table.hash_table`.
2. Definir a classe e a tabela hash interna `self._postings = HashMap()`.
3. Implementar `build(articles, stopwords)`: para cada token de cada artigo, se `not stopwords.is_common(token)`, adicionar o `article.id` ao `HashSet` do token em `self._postings`.
4. Implementar `get_postings()` usando `self._postings.get(word, HashSet())`.
5. Escrever testes unitários validando que stopwords não são indexadas e termos relevantes são resgatados.

---

## Issue #6 — `Searcher`: algoritmo de pontuação e ranking

**Descrição**
Implementar o algoritmo que recebe as palavras específicas da consulta, consulta o `InvertedIndex`, acumula a pontuação por artigo, resolve as referências para os objetos `Article` e retorna a lista de resultados ordenada por relevância.

**Critérios de aceitação**
- [ ] Método `Searcher.search(query_terms: list[str], articles: HashMap[int, Article], threshold: float = 0.5) -> list[SearchResult]`.
- [ ] Usa um contador/acumulador (`HashMap[int, int]` ou `defaultdict(int)`) para acumular quantos termos distintos da consulta cada artigo contém.
- [ ] Filtra artigos cuja proporção (`count / len(query_terms)`) seja `>= threshold`.
- [ ] Busca os objetos `Article` completos usando `articles[article_id]` e instancia os objetos `SearchResult(article=article, score=score)`.
- [ ] Resultado ordenado por `score` decrescente (desempate por `article.number` para saída determinística).
- [ ] Consulta sem palavras específicas retorna lista vazia sem erro.
- [ ] Testado com o índice construído na Issue #5.

**Passos base**
1. Implementar o loop de acumulação (`word` → `posting set` (`HashSet[int]`) → incrementar contador por `article_id`).
2. Filtrar pelos artigos que atingem o `threshold`.
3. Resolver os objetos `Article` via `articles[article_id]` e instanciar `SearchResult(article=article, score=score)`.
4. Ordenar o resultado por `score` e retornar.
5. Escrever testes unitários.

---

## Issue #7 — `SearchResult` e exibição ao usuário

**Descrição**
Representar e apresentar os resultados da busca de forma legível. Como a entidade `SearchResult` armazena o próprio objeto `Article`, a função de exibição não precisa receber o mapa de artigos, ficando totalmente desacoplada da busca.

**Critérios de aceitação**
- [ ] `@dataclass SearchResult` com campos `article: Article` (referência direta ao objeto do artigo) e `score: float` (ou `int`).
- [ ] Função `display_results(results: list[SearchResult]) -> None` (ou `-> str`, se preferir testável) formata e exibe número do artigo, título da seção, pontuação e o trecho do texto direto a partir de `result.article`.
- [ ] Caso não haja resultados, exibe mensagem clara ao usuário.
- [ ] Testado: formatação correta para 0, 1 e múltiplos resultados.

**Passos base**
1. Definir a `@dataclass SearchResult` com os campos `article: Article` e `score: float`.
2. Implementar `display_results(results)` acessando `result.article.number`, `result.article.section_title` e `result.article.text`.
3. Escrever testes sobre a função de formatação.

---

## Issue #8 — Orquestração e ponto de entrada (CLI simples)

**Descrição**
Amarrar todas as peças em um fluxo executável: carregar regulamento e stopwords uma vez, e então aceitar consultas repetidas do usuário via linha de comando.

**Critérios de aceitação**
- [ ] Script `main.py` (ou `cli.py`) inicializa `RegulationLoader`, `StopWords` e `InvertedIndex` uma única vez ao iniciar.
- [ ] Loop de leitura de consultas do usuário (`input()`) até comando de saída (ex: "sair").
- [ ] Cada consulta aciona `QueryProcessor` → `Searcher` → `display_results`, sem re-carregar dados a cada iteração.
- [ ] Tratamento de erro amigável se o regulamento não carregar (mensagem clara, não stack trace cru).
- [ ] Testado manualmente com pelo menos 5 consultas diferentes cobrindo temas variados do regulamento.

**Passos base**
1. Escrever o script de inicialização (setup único) importando as estruturas de `hash_table.hash_table`.
2. Implementar o loop de interação.
3. Conectar as classes das issues #4, #6 e #7.
4. Testar manualmente o fluxo ponta a ponta.

---

## Issue #9 — Benchmark e validação da análise de complexidade

**Descrição**
Validar empiricamente o ganho de desempenho do `InvertedIndex` em relação a uma implementação de busca por força bruta (equivalente à proposta original), para embasar a análise de complexidade do relatório técnico.

**Critérios de aceitação**
- [ ] Implementação de referência `brute_force_search()` que replica o algoritmo da proposta original (varre todos os artigos, conta palavras específicas presentes).
- [ ] Script de benchmark que executa ambas as buscas sobre o mesmo conjunto de dados e mede tempo de execução (`time.perf_counter`).
- [ ] Teste de corretude: os dois algoritmos retornam o **mesmo conjunto de artigos** para as mesmas consultas (validação cruzada — se divergir, há bug em um dos dois).
- [ ] Benchmark executado com pelo menos 2 tamanhos de regulamento (ex: 50 artigos e 500 artigos sintéticos) para evidenciar a diferença de escalabilidade.
- [ ] Resultados (tabela ou gráfico) documentados no relatório técnico, com tempos médios de múltiplas execuções.

**Passos base**
1. Implementar `brute_force_search()` isolada, reutilizando `Article` e `QueryProcessor` (mas não o `InvertedIndex`).
2. Escrever teste de corretude comparando as duas abordagens.
3. Gerar dados sintéticos de regulamento (script auxiliar) para os testes de escala.
4. Escrever script de benchmark e salvar resultados (CSV ou print formatado).
5. Levar os números para a seção de análise de complexidade do relatório.

---

## Observações gerais para todas as issues

- Todas as estruturas de dados customizadas devem ser importadas de `hash_table.hash_table`:
  ```python
  from hash_table.hash_table import HashMap, HashSet
  ```
- Cada issue deve ter seus testes na mesma PR/commit da implementação — nenhuma issue é considerada "pronta" sem os testes dos critérios de aceitação passando.
- Usar `dataclasses` do Python para as entidades (`Article`, `SearchResult`) reduz boilerplate e deixa o código mais próximo do diagrama de classes do relatório.
- A normalização e tokenização de texto (Issue #1/#4) é centralizada na função `tokenize(text: str)` do módulo `text_utils.py` — evita duplicar lógica e garante consistência total entre indexação, consultas e o benchmark.
