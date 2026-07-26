from tree.Node import Node
class AVLTree:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            #print("Node is None, returning height as -1")
            return -1
        return node.height
        
    def update_height(self, node):
        if node is not None:
            node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

    def get_balance(self, node):
        if node is None:
            #print("Node is None, returning balance as 0")
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def rotate_right(self, y):
        new_node = y.left
        sub_tree2 = new_node.right
        new_node.right = y
        y.left = sub_tree2
        self.update_height(y)
        self.update_height(new_node)
        return new_node
    
    def rotate_left(self, x):
        new_node = x.right
        sub_tree2 = new_node.left
        new_node.left = x
        x.right = sub_tree2
        self.update_height(x)
        self.update_height(new_node)
        return new_node

    def balance(self, node):
        balance_factor = self.get_balance(node)
        # caso 1: desbalanceamento na esquerda
        if balance_factor > 1:
            if self.get_balance(node.left) < 0:
                node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        # caso 2: desbalanceamento na direita
        if balance_factor < -1:
            if self.get_balance(node.right) > 0:
                node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        return node

    def insert(self, key, value):
        self.root = self._insert(self.root, key, value)

    def _insert(self, node, key, value):
        # Se a posição estiver vazia, insere o nó
        if node is None:
            # Se a 'key' já for um objeto de Nó (TermNode ou Node)
            if hasattr(key, 'key') and hasattr(key, 'height'):
                return key
            return Node(key, value)

        # Extrai as chaves reais para fazer a comparação correta
        k_nova = key.key if hasattr(key, 'key') else key
        k_atual = node.key if hasattr(node, 'key') else node

        if k_nova < k_atual:
            node.left = self._insert(node.left, key, value)
        elif k_nova > k_atual:
            node.right = self._insert(node.right, key, value)
        else:
            # Se a chave já existe, atualiza o valor
            node.value = value

        # Atualiza altura e aplica balanceamento
        self.update_height(node)
        return self.balance(node)

    def remove_iterative(self, key):
        stack = []
        curr = self.root
        parent = None

        # Busca o nó guardando o caminho na pilha
        while curr is not None and curr.key != key:
            parent = curr
            stack.append(curr)
            if key < curr.key:
                curr = curr.left
            else:
                curr = curr.right

        if curr is None:
            return

        # Caso 1 e 2: Tem no máximo 1 filho
        if curr.left is None or curr.right is None:
            new_curr = curr.left if curr.left is not None else curr.right

            if parent is None:
                self.root = new_curr
            elif parent.left == curr:
                parent.left = new_curr
            else:
                parent.right = new_curr

        # Caso 3: Tem 2 filhos
        else:
            # Busca o sucessor (menor da direita)
            succ_parent = curr
            succ = curr.right
            stack.append(curr)

            while succ.left is not None:
                succ_parent = succ
                stack.append(succ)
                succ = succ.left

            # Substitui os dados
            curr.key = succ.key
            curr.value = succ.value
            
            # Se for um TermNode, copia também a árvore de páginas
            if hasattr(succ, 'paginas_tree'):
                curr.paginas_tree = succ.paginas_tree

            # Remove o sucessor
            if succ_parent.left == succ:
                succ_parent.left = succ.right
            else:
                succ_parent.right = succ.right
        while stack:
            node = stack.pop()
            self.update_height(node)
            
            # Atualiza o ponteiro do pai para a nova raiz da subárvore rebalanceada
            balanced_node = self.balance(node)
            if stack:
                top = stack[-1]
                if top.left == node:
                    top.left = balanced_node
                else:
                    top.right = balanced_node
            else:
                self.root = balanced_node

    def in_order(self):
        yield from self._in_order(self.root)

    def _in_order(self, node):
        if node is not None:
            yield from self._in_order(node.left)   #  Esquerda
            yield node                             #  Nó Atual
            yield from self._in_order(node.right)  #  Direita

    def search(self, key):
        curr = self.root
        while curr is not None:
            if key < curr.key:
                curr = curr.left
            elif key > curr.key:
                curr = curr.right
            else:
                return curr
        return None