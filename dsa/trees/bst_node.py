from __future__ import annotations

from typing import Any


class BSTNode:
    def __init__(self, val: Any = None) -> None:
        self.left: BSTNode | None = None
        self.right: BSTNode | None = None
        self.val = val

    # O(logn) for insert
    def insert(self, val: Any) -> None:
        if not self.val:
            self.val = val
            return

        if self.val == val:
            return

        if val < self.val:
            if self.left is None:
                self.left = BSTNode(val)
                return

            self.left.insert(val)
            return

        if self.right is None:
            self.right = BSTNode(val)
            return
        
        self.right.insert(val)

    
    def get_min(self) -> Any:
        if self.left is None:
            return self.val
        else:
            return self.left.get_min()

    def get_max(self) -> Any:
        if self.right is None:
            return self.val
        else:
            return self.right.get_max()

    # O(logn) for deletion
    def delete(self, val: Any) -> BSTNode | None:
        if self.val is None:
            return None
        
        if val < self.val:
            if self.left is not None:
                self.left = self.left.delete(val)
            return self

        if val > self.val:
            if self.right is not None:
                self.right = self.right.delete(val)
            return self

        if self.right is None:
            return self.left

        if self.left is None:
            return self.right

        successor_val = self.right.get_min()
        self.val = successor_val
        self.right = self.right.delete(successor_val)
        return self

    
    def preorder(self, visited: list[Any]) -> list[Any]:
        if self.val is not None:
            visited.append(self.val)

            if isinstance(self.left, BSTNode):
                self.left.preorder(visited)
            
            if isinstance(self.right, BSTNode):
                self.right.preorder(visited)

        return visited


    def postorder(self, visited: list[Any]) -> list[Any]: 
        if isinstance(self.left, BSTNode):
            self.left.postorder(visited)

        if isinstance(self.right, BSTNode): 
            self.right.postorder(visited)

        visited.append(self.val)

        return visited

    def inorder(self, visited: list[Any]) -> list[Any]:
        if isinstance(self.left, BSTNode):
            self.left.inorder(visited)

        visited.append(self.val)

        if isinstance(self.right, BSTNode): 
            self.right.inorder(visited)

        return visited

    def exists(self, val: Any) -> bool:
        if self.val == val:
            return True

        if val < self.val and isinstance(self.left, BSTNode):
            return self.left.exists(val)

        if isinstance(self.right, BSTNode):
            return self.right.exists(val)

        return False

    def height(self) -> int:
        if self.val is None:
            return 0

        left_height, right_height = 1, 1

        if isinstance(self.left, BSTNode):
            left_height += self.left.height()

        if isinstance(self.right, BSTNode):
            right_height += self.right.height()

        return max(left_height, right_height)