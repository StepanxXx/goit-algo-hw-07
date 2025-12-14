from node import Node

def get_tree_sum(node: Node):
    tree_sum = 0
    stack = [node]
    while stack:
        node = stack.pop()
        tree_sum += node.key
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    return tree_sum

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
    tree_sum = get_tree_sum(root_avl)
    print(f"\nСума усіх значень у дерева має бути {sum(keys)}: ", tree_sum)


    print("\nДвійкове дерево пошуку:")
    root_binar_tree = None
    keys = [10, 20, 30, 25, 28, 27, -1, 15, 5, 7, 3, 8, 40, 50, 45, 26]
    for key in keys:
        root_binar_tree = insert_binar_tree(root_binar_tree, key)
    print_tree(root_binar_tree)
    tree_sum = get_tree_sum(root_binar_tree)
    print(f"\nСума усіх значень у дерева має бути {sum(keys)}: ", tree_sum)

if __name__ == "__main__":
    main()
