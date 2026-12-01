class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def get_height(node):
    return node.height if node else 0


def get_balance(node):
    return get_height(node.left) - get_height(node.right) if node else 0


def update_height(node):
    node.height = 1 + max(get_height(node.left), get_height(node.right))


def right_rotate(y):
    x = y.left
    t2 = x.right

    # Perform rotation
    x.right = y
    y.left = t2

    # Update heights (child first, then new parent)
    update_height(y)
    update_height(x)

    return x


def left_rotate(x):
    y = x.right
    t2 = y.left

    # Perform rotation
    y.left = x
    x.right = t2

    # Update heights (child first, then new parent)
    update_height(x)
    update_height(y)

    return y


def insert(node, key):
    # 1. Standard BST insertion
    if not node:
        return AVLNode(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node  # Duplicate keys ignored

    # 2. Update height of ancestor node
    update_height(node)

    # 3. Check balance factor and rebalance if needed
    balance = get_balance(node)

    # Left-Left (LL) case
    if balance > 1 and key < node.left.key:
        return right_rotate(node)

    # Right-Right (RR) case
    if balance < -1 and key > node.right.key:
        return left_rotate(node)

    # Left-Right (LR) case
    if balance > 1 and key > node.left.key:
        node.left = left_rotate(node.left)
        return right_rotate(node)

    # Right-Left (RL) case
    if balance < -1 and key < node.right.key:
        node.right = right_rotate(node.right)
        return left_rotate(node)

    return node


def preorder_traversal(node):
    if not node:
        return []
    return [node.key] + preorder_traversal(node.left) + preorder_traversal(node.right)


if __name__ == "__main__":
    initial_elements = [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]
    root = None

    for elem in initial_elements:
        root = insert(root, elem)

    print("Preorder before inserting 44:", preorder_traversal(root))

    # Insert element 44
    root = insert(root, 44)
    print("New root after inserting 44:", root.key)
    print("Preorder after inserting 44: ", preorder_traversal(root))