from typing import Any

class HashMap:
    def get(self, key: str) -> Any:
        index = self.key_to_index(key)
        if index > len(self.hashmap):
            raise Exception("sorry, key not found")
        
        item = self.hashmap[index]
        
        if item is None:
            raise Exception("sorry, key not found")
        else:
            return item[1]

    
    def insert(self, key: str, value: Any) -> None:
        index = self.key_to_index(key)
        self.hashmap[index] = (key, value)

    # don't touch below this line

    def __init__(self, size: int) -> None:
        self.hashmap = [None for i in range(size)]

    def key_to_index(self, key: str) -> int:
        total = 0
        for c in key:
            total += ord(c)
        return total % len(self.hashmap)

    def __repr__(self) -> str:
        final = ""
        for i, v in enumerate(self.hashmap):
            if v is not None:
                final += f" - {i}: {v!s}\n"
            else:
                final += f" - {i}: None\n"
        return final
