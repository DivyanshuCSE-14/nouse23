"""FIFO Queue implementation."""

from __future__ import annotations

from collections import deque
from typing import Generic, Iterable, Iterator, TypeVar

T = TypeVar("T")


class Queue(Generic[T]):
    """A first-in, first-out (FIFO) queue backed by collections.deque."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._items: deque[T] = deque(items) if items is not None else deque()

    def enqueue(self, item: T) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> T:
        """Remove and return the front item. Raises IndexError if empty."""
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self) -> T:
        """Return the front item without removing it. Raises IndexError if empty."""
        if not self._items:
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Return True if the queue is empty."""
        return not self._items

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def __repr__(self) -> str:
        return f"Queue({list(self._items)!r})"
