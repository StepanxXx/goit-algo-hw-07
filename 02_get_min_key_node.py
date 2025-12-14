from node import Node

def get_min_key_node(node: Node):
    current = node
    while current.left is not None:
        current = current.left
    return current.key

def main():
    from avl import insert as insert_avl
    from binar_tree import insert as insert_binar_tree
    from print_tree_iterative import print_tree_iterative as print_tree

    print("\nAVL-дерево:")  
    root_avl = None
    keys = [10, 20, 30, 25, 28, 27, -1, 15, 5, 7, 3, 8, 40, 50, 45, 26]
    for key in keys:
        root_avl = insert_avl(root_avl, key)
    print_tree(root_avl)
    min_node = get_min_key_node(root_avl)
    print("\nНайменше значення у дереві:", min_node)


    print("\nДвійкове дерево пошуку:")
    root_binar_tree = None
    keys = [10, 20, 30, 25, 28, 27, -1, 15, 5, 7, 3, 8, 40, 50, 45, 26]
    for key in keys:
        root_binar_tree = insert_binar_tree(root_binar_tree, key)
    print_tree(root_binar_tree)
    min_node = get_min_key_node(root_binar_tree)
    print("\nНайменше значення у дереві:", min_node)

if __name__ == "__main__":
    main()
