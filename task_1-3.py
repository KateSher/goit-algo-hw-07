class Node:
    def __init__(self, key: int):
        self.left = None
        self.right = None
        self.val = key


def insert(root: Node | None, key: int) -> Node:
    if root is None:
        return Node(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def find_max_value(root: Node | None) -> int | None:
    # Знаходимо найбільше значення: у BST це крайній правий вузол
    if root is None:
        return None
    cur = root
    while cur.right is not None:
        cur = cur.right
    return cur.val


def find_min_value(root: Node | None) -> int | None:
    # Знаходимо найменше значення: у BST це крайній лівий вузол
    if root is None:
        return None
    cur = root
    while cur.left is not None:
        cur = cur.left
    return cur.val


def sum_values(root: Node | None) -> int:
    # Обчислюємо суму всіх значень: сума поточного вузла + лівого + правого піддерева
    if root is None:
        return 0
    return root.val + sum_values(root.left) + sum_values(root.right)


if __name__ == "__main__":
    values = [10, 5, 15, 3, 7, 12, 18, 1, 4]
    root = None
    for v in values:
        root = insert(root, v)

    print("Максимальне значення:", find_max_value(root))
    print("Мінімальне значення:", find_min_value(root))
    print("Сума всіх значень:", sum_values(root))