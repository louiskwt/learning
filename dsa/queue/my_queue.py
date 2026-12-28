from typing import Any

# O(1) for push, pop, peek and size
# O(n) for searching anything not in the head of the queue

class Queue:
    def __init__(self) -> None:
        self.items: list[Any] = []

    def push(self, item: Any) -> None:
        self.items.insert(0, item)

    def pop(self) -> Any:
        if not self.items:
            return None
        item = self.items[-1]
        del self.items[-1]
        return item 

    def peek(self) -> Any:
        if not self.items:
            return None
        return self.items[-1]

    def size(self) -> int:
        return len(self.items)