from node import Node

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if root.key < key:
            root.right = insert(root.right, key)
        else:
            root.left = insert(root.left, key)
    return root

def inorder(root: Node):
    if root:
        inorder(root.left)
        print(root.key, end=' ')
        inorder(root.right)

if __name__ == "__main__":
    from print_tree_iterative import print_tree_iterative as print_tree
    root = None
    keys = [10, 20, 30, 25, 28, 27, -1, 15, 5, 7, 3, 8, 40, 50, 45, 26]
    for key in keys:
        root = insert(root, key)
    print_tree(root)
