class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
            return

        current = self.root

        while True:
            if data < current.data:
                if current.left is None:
                    current.left = Node(data)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(data)
                    return
                current = current.right

    def search(self, target):
        current = self.root

        while current is not None:
            if target == current.data:
                return current

            if target < current.data:
                current = current.left
            else:
                current = current.right

        return None

    def delete(self, target):
        parent = None
        current = self.root

        # Procura o nó que será removido
        while current is not None and current.data != target:
            parent = current

            if target < current.data:
                current = current.left
            else:
                current = current.right

        if current is None:
            return

        if current.left is not None and current.right is not None:
            successor_parent = current
            successor = current.right

            while successor.left is not None:
                successor_parent = successor
                successor = successor.left

            current.data = successor.data
            parent = successor_parent
            current = successor

        child = current.right if current.left is None else current.left

        if parent is None:
            self.root = child
        elif parent.left is current:
            parent.left = child
        else:
            parent.right = child

    def min(self):
        if self.root is None:
            return None

        current = self.root
        while current.left:
            current = current.left

        return current.data

    def max(self):
        if self.root is None:
            return None

        current = self.root
        while current.right:
            current = current.right

        return current.data

    def inorder(self):
        result = []
        stack = []
        current = self.root

        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.left

            current = stack.pop()
            result.append(current.data)
            current = current.right

        return result

    def height(self):
        if self.root is None:
            return -1

        queue = [self.root]
        height = -1

        while queue:
            height += 1
            next_level = []

            for node in queue:
                if node.left:
                    next_level.append(node.left)
                if node.right:
                    next_level.append(node.right)

            queue = next_level

        return height
