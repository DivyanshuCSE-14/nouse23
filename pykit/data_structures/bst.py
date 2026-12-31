"""Binary search tree implementation."""

from __future__ import annotations

from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class _BSTNode(Generic[T]):
    __slots__ = ("value", "left", "right")

    def __init__(self, value: T) -> None:
        self.value = value
        self.left: _BSTNode[T] | None = None
        self.right: _BSTNode[T] | None = None


class BinarySearchTree(Generic[T]):
    """Unbalanced binary search tree supporting insert, search, delete, and inorder iteration."""

    def __init__(self) -> None:
        self._root: _BSTNode[T] | None = None
        self._size = 0

    def insert(self, value: T) -> None:
        if self._root is None:
            self._root = _BSTNode(value)
            self._size += 1
            return
        curr = self._root
        while True:
            if value < curr.value:  # type: ignore[operator]
                if curr.left is None:
                    curr.left = _BSTNode(value)
                    self._size += 1
                    return
                curr = curr.left
            elif value > curr.value:  # type: ignore[operator]
                if curr.right is None:
                    curr.right = _BSTNode(value)
                    self._size += 1
                    return
                curr = curr.right
            else:
                return

    def contains(self, value: T) -> bool:
        curr = self._root
        while curr is not None:
            if value == curr.value:
                return True
            curr = curr.left if value < curr.value else curr.right  # type: ignore[operator]
        return False

    def min_value(self) -> T:
        if self._root is None:
            raise ValueError("BST is empty")
        curr = self._root
        while curr.left is not None:
            curr = curr.left
        return curr.value

    def max_value(self) -> T:
        if self._root is None:
            raise ValueError("BST is empty")
        curr = self._root
        while curr.right is not None:
            curr = curr.right
        return curr.value

    def delete(self, value: T) -> bool:
        self._root, deleted = self._delete_node(self._root, value)
        if deleted:
            self._size -= 1
        return deleted

    def _delete_node(self, node: _BSTNode[T] | None, value: T) -> tuple[_BSTNode[T] | None, bool]:
        if node is None:
            return None, False
        if value < node.value:  # type: ignore[operator]
            node.left, deleted = self._delete_node(node.left, value)
            return node, deleted
        if value > node.value:  # type: ignore[operator]
            node.right, deleted = self._delete_node(node.right, value)
            return node, deleted
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.value = successor.value
        node.right, _ = self._delete_node(node.right, successor.value)
        return node, True

    def inorder(self) -> list[T]:
        return list(self)

    def __iter__(self) -> Iterator[T]:
        stack: list[_BSTNode[T]] = []
        curr = self._root
        while curr is not None or stack:
            while curr is not None:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            yield curr.value
            curr = curr.right

    def __contains__(self, value: T) -> bool:
        return self.contains(value)

    def __len__(self) -> int:
        return self._size
