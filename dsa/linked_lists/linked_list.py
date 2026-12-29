from linked_list_node import Node


class LinkedList:
    head: Node | None

    def __init__(self) -> None:
        self.head = None

    def add_to_head(self, node: Node) -> None:
        node.next = self.head
        self.head = node
         

    def add_to_tail(self, node: Node) -> None:
        if self.head is None:
            self.head = node
            return

        last_node = self.head

        for n in self:
            last_node = n
        
        last_node.next = node


    def __iter__(self):
        node = self.head
        while node is not None:
            yield node
            node = node.next

    # don't touch below this line

    def __repr__(self) -> str:
        nodes = []
        for node in self:
            nodes.append(node.val)
        return " -> ".join(nodes)
