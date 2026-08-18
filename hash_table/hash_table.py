class HashMap:
    def __init__(self, size: int = 31, hash_function=None, max_load_factor: float = 0.75):
        if hash_function is None:
            # Fallback seguro para o hash se nada for passado
            hash_function = hash

        self.size = size
        self.hash_function = hash_function
        self.max_load_factor = max_load_factor
        self.count = 0
        # Buckets inicializados com listas vazias para encadeamento
        self.buckets = [[] for _ in range(self.size)]

    def _get_index(self, key) -> int:
        """Calcula o índice do bucket aplicando o módulo no hash da chave."""
        raw_hash = self.hash_function(key)
        return abs(raw_hash) % self.size

    def _resize(self, new_size: int):
        """Redimensiona a tabela hash e redistribui (rehash) todos os elementos."""
        old_buckets = self.buckets
        self.size = new_size
        self.buckets = [[] for _ in range(self.size)]
        self.count = 0

        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)

    def insert(self, key, value):
        """Insere ou atualiza o valor correspondente à chave."""
        index = self._get_index(key)
        bucket = self.buckets[index]

        # Verifica se a chave já existe no bucket (Atualização)
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        # Se não encontrou, insere no final da lista do bucket
        bucket.append((key, value))
        self.count += 1

        # Verifica se precisa redimensionar (Rehash)
        if self.count / self.size > self.max_load_factor:
            self._resize(self.size * 2)

    def search(self, key):
        """Retorna o valor associado à chave, ou None se não existir."""
        index = self._get_index(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def get(self, key, default=None):
        """Retorna o valor associado à chave, ou default se não existir."""
        val = self.search(key)
        return val if val is not None else default

    def remove(self, key) -> bool:
        """Remove a chave e seu valor. Retorna True se removeu, False se não achou."""
        index = self._get_index(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                return True
        return False

    def keys(self):
        """Retorna uma lista com todas as chaves presentes na tabela."""
        all_keys = []
        for bucket in self.buckets:
            for k, _ in bucket:
                all_keys.append(k)
        return all_keys

    def values(self):
        """Retorna uma lista com todos os valores presentes na tabela."""
        all_values = []
        for bucket in self.buckets:
            for _, v in bucket:
                all_values.append(v)
        return all_values

    def items(self):
        """Retorna uma lista de tuplas (chave, valor) presentes na tabela."""
        all_items = []
        for bucket in self.buckets:
            for k, v in bucket:
                all_items.append((k, v))
        return all_items

    # Dunder Methods
    def __setitem__(self, key, value):
        self.insert(key, value)

    def __getitem__(self, key):
        val = self.search(key)
        if val is None and key not in self:
            raise KeyError(key)
        return val

    def __delitem__(self, key):
        if not self.remove(key):
            raise KeyError(key)

    def __contains__(self, key) -> bool:
        index = self._get_index(key)
        bucket = self.buckets[index]
        return any(k == key for k, _ in bucket)

    def __len__(self) -> int:
        return self.count

    def __iter__(self):
        for bucket in self.buckets:
            for k, _ in bucket:
                yield k

    def __repr__(self) -> str:
        items_str = ", ".join(f"{repr(k)}: {repr(v)}" for k, v in self.items())
        return f"HashMap({{{items_str}}})"


class HashSet:
    """
    Estrutura de conjunto (HashSet) implementada via composição utilizando o HashMap.
    Armazena apenas elementos únicos.
    """
    def __init__(self, initial_capacity: int = 31):
        self._map = HashMap(size=initial_capacity)

    def add(self, element) -> bool:
        """Adiciona um elemento ao conjunto. Retorna True se adicionou, False se já existia."""
        if element in self._map:
            return False
        self._map.insert(element, True)
        return True

    def remove(self, element) -> bool:
        """Remove um elemento do conjunto. Retorna True se removeu, False se não achou."""
        return self._map.remove(element)

    def contains(self, element) -> bool:
        """Verifica se o elemento pertence ao conjunto."""
        return element in self._map

    def to_list(self) -> list:
        """Retorna os elementos do conjunto como uma lista."""
        return self._map.keys()

    def union(self, other: "HashSet") -> "HashSet":
        """Retorna a união entre este conjunto e outro HashSet."""
        res = HashSet()
        for elem in self:
            res.add(elem)
        for elem in other:
            res.add(elem)
        return res

    def intersection(self, other: "HashSet") -> "HashSet":
        """Retorna a intersecção entre este conjunto e outro HashSet."""
        res = HashSet()
        for elem in self:
            if elem in other:
                res.add(elem)
        return res

    # Dunder Methods
    def __contains__(self, element) -> bool:
        return self.contains(element)

    def __len__(self) -> int:
        return len(self._map)

    def __iter__(self):
        return iter(self._map)

    def __repr__(self) -> str:
        elements_str = ", ".join(repr(k) for k in self._map.keys())
        return f"HashSet({{{elements_str}}})"
