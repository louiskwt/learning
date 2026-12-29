from linked_list_node import Node

# It can have O(1) push and pop
# A Queue that uses an array doesn't have O(1) pushes and pops because
# when elements are added or removed from the first index, all the itesm need to shift
# which takes O(n) time

class LLQueue:
    def remove_from_head(self) -> Node | None:
        if self.head is None:
            return None

        removed_head = self.head
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        removed_head.set_next(None)
        return removed_head 

    # don't touch below this line

    def add_to_tail(self, node: Node) -> None:
        if self.tail is None:
            self.head = node
            self.tail = node
            return
        assert self.tail is not None
        self.tail.set_next(node)
        self.tail = node

    def __init__(self) -> None:
        self.tail: Node | None = None
        self.head: Node | None = None

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node
            node = node.next

    def __repr__(self) -> str:
        nodes = []
        for node in self:
            nodes.append(node.val)
        return " <- ".join(nodes)
