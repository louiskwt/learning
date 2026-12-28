from typing import Any

# size, push, pop, peek are O(1) ops
# BigO for getting to the bottom is O(n)

class Stack:
    def __init__(self) -> None:
        self.items: list[Any] = []

    def push(self, item: Any) -> None:
        self.items.append(item)

    def size(self) -> int:
        return len(self.items)

    def pop(self) -> Any:
        if not self.items:
            return None
        return self.items.pop()

    def peek(self) -> Any:
        if not self.items:
            return None
        return self.items[-1] 