"""Doubly linked list implementation."""

from __future__ import annotations

from typing import Generic, Iterable, Iterator, TypeVar

T = TypeVar("T")


class _DNode(Generic[T]):
    __slots__ = ("value", "prev", "next")

    def __init__(self, value: T) -> None:
        self.value = value
        self.prev: _DNode[T] | None = None
        self.next: _DNode[T] | None = None


class DoublyLinkedList(Generic[T]):
    """A doubly linked list supporting O(1) insertion and removal at both ends."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._head: _DNode[T] | None = None
        self._tail: _DNode[T] | None = None
        self._size = 0
        if items is not None:
            for item in items:
                self.append(item)

    def prepend(self, value: T) -> None:
        node = _DNode(value)
        if self._head is None:
            self._head = self._tail = node
        else:
            node.next = self._head
            self._head.prev = node
            self._head = node
        self._size += 1

    def append(self, value: T) -> None:
        node = _DNode(value)
        if self._tail is None:
            self._head = self._tail = node
        else:
            node.prev = self._tail
            self._tail.next = node
            self._tail = node
        self._size += 1

    def pop_front(self) -> T:
        if self._head is None:
            raise IndexError("pop_front from empty doubly linked list")
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        else:
            self._head.prev = None
        self._size -= 1
        return value

    def pop_back(self) -> T:
        if self._tail is None:
            raise IndexError("pop_back from empty doubly linked list")
        value = self._tail.value
        self._tail = self._tail.prev
        if self._tail is None:
            self._head = None
        else:
            self._tail.next = None
        self._size -= 1
        return value

    def reversed_iter(self) -> Iterator[T]:
        curr = self._tail
        while curr is not None:
            yield curr.value
            curr = curr.prev

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        curr = self._head
        while curr is not None:
            yield curr.value
            curr = curr.next

    def __repr__(self) -> str:
        return f"DoublyLinkedList({list(self)!r})"
