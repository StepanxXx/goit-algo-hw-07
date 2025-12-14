from node import Node

def print_tree_iterative(root: Node):
    """Ітеративна візуалізація дерева, порядок праворуч→вузол→ліворуч."""
    if root is None:
        print("(порожнє дерево)")
        return

    # Стек кадрів: (node, prefix, is_left, is_root, processed)
    # prefix — готова частина перед конектором;
    stack = [(root, "", False, True, False)]

    while stack:
        node, prefix, is_left, is_root, processed = stack.pop()
        if node is None:
            continue

        val = node.val if hasattr(node, "val") \
            else node.key if hasattr(node, "key") \
            else str(node)

        if processed:
            if is_root:
                print(str(val))
            else:
                connector = "└── " if is_left else "┌── "
                print(prefix + connector + str(val))
        else:
            has_left = node.left is not None
            has_right = node.right is not None

            # Префікси для дітей: корінь не додає вертикалей, далі як у рекурсивній версії
            if is_root:
                right_prefix = ""
                left_prefix = ""
            else:
                right_prefix = prefix + ("│   " if is_left else "    ")
                left_prefix = prefix + ("    " if is_left else "│   ")

            # Порядок push: лівий, вузол(ready), правий → друк: правий, вузол, лівий
            if has_left:
                stack.append((node.left, left_prefix, True, False, False))

            stack.append((node, prefix, is_left, is_root, True))

            if has_right:
                stack.append((node.right, right_prefix, False, False, False))
