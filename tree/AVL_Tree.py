from tree.Node import Node

class AVLTree:
    def __init__(self):
        self.root = None
    
    def __len__(self):
        return self._count(self.root)
    
    def _count(self, node):
        if node is None:
            return 0
        return 1 + self._count(node.left) + self._count(node.right)

    def get_height(self, node):
        if node is None:
            return -1
        return node.height

    def update_height(self, node):
        if node is not None:
            node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

    def get_balance(self, node):
        if node is None:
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
        if node is None:
            return None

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

    def insert(self, key, value=None):
        self.root = self._insert(self.root, key, value)

    def _insert(self, node, key, value):
        if node is None:
            if isinstance(key, Node):
                return key
            return Node(key, value)

        k_nova = key.key if isinstance(key, Node) else key
        k_atual = node.key

        if k_nova < k_atual:
            node.left = self._insert(node.left, key, value)
        elif k_nova > k_atual:
            node.right = self._insert(node.right, key, value)
        else:
            if value is not None:
                node.value = value
            return node

        self.update_height(node)
        return self.balance(node)

    def remove(self, key):
        k_rem = key.key if isinstance(key, Node) else key
        self.root = self._remove(self.root, k_rem)

    def _min_value_node(self, node):
        curr = node
        while curr.left is not None:
            curr = curr.left
        return curr

    def _remove(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._remove(node.left, key)
        elif key > node.key:
            node.right = self._remove(node.right, key)
        else:
            if node.left is None:
                temp = node.right
                node = None
                return temp
            elif node.right is None:
                temp = node.left
                node = None
                return temp

            succ = self._min_value_node(node.right)
            node.key = succ.key
            node.value = succ.value
            node.right = self._remove(node.right, succ.key)

        if node is None:
            return None

        self.update_height(node)
        return self.balance(node)

    def search(self, key):
        k_busca = key.key if isinstance(key, Node) else key
        curr = self.root
        while curr is not None:
            if k_busca < curr.key:
                curr = curr.left
            elif k_busca > curr.key:
                curr = curr.right
            else:
                return curr
        return None

    def in_order(self):
        yield from self._in_order(self.root)

    def _in_order(self, node):
        if node is not None:
            yield from self._in_order(node.left)
            yield node
            yield from self._in_order(node.right)

