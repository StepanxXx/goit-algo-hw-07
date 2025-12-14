class Comment:
    def __init__(self, text, author):
        self.text = text
        self.author = author
        self.replies: list[Comment] = []
        self.is_deleted = False

    def add_reply(self, reply: Comment):
        self.replies.append(reply)

    def remove_reply(self):
        self.text = "Цей коментар було видалено."
        self.is_deleted = True

    def display(self, level=0):
        stack = [(self, level)]
        while stack:
            node, level = stack.pop()
            print("    " * level + f"{node.author}: {node.text}")
            for reply in range(len(node.replies) - 1, -1, -1):
                stack.append((node.replies[reply], level + 1))


def main():
    root_comment = Comment("Яка чудова книга!", "Бодя")
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")

    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)

    reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
    reply1.add_reply(reply1_1)

    reply1.remove_reply()

    root_comment.display()

if __name__ == "__main__":
    main()
