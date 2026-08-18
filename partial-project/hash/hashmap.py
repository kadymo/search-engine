class HashMap:
    def __init__(self, size: int = 31, hash_function=None):
        if hash_function is None:
            # Fallback seguro para o hash  se nada for passado
            hash_function = hash

        self.size = size
        self.hash_function = hash_function
        # Buckets inicializados com listas vazias para encadeamento
        self.buckets = [[] for _ in range(self.size)]

    def _get_index(self, key) -> int:
        #Calcula o índice do bucket aplicando o módulo no hash da chave.
        raw_hash = self.hash_function(key)
        return abs(raw_hash) % self.size

    def insert(self, key, value):
        #Insere ou atualiza o valor correspondente à chave.
        index = self._get_index(key)
        bucket = self.buckets[index]

        # Verifica se a chave já existe no bucket (Atualização)
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        # Se não encontrou, insere no final da lista do bucket 
        bucket.append((key, value))

    def search(self, key):
        #Retorna o valor associado à chave, ou None se não existir.
        index = self._get_index(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def remove(self, key) -> bool:
        #Remove a chave e seu valor. Retorna True se removeu, False se não achou.
        index = self._get_index(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return True
        return False