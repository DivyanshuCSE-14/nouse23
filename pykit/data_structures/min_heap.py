"""Binary min-heap implementation."""

from __future__ import annotations

import heapq
from typing import Generic, Iterable, TypeVar

T = TypeVar("T")


class MinHeap(Generic[T]):
    """A binary min-heap where the smallest item is always at the root."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._heap: list[T] = list(items) if items is not None else []
        heapq.heapify(self._heap)

    def push(self, item: T) -> None:
        heapq.heappush(self._heap, item)

    def pop(self) -> T:
        if not self._heap:
            raise IndexError("pop from empty MinHeap")
        return heapq.heappop(self._heap)

    def peek(self) -> T:
        if not self._heap:
            raise IndexError("peek from empty MinHeap")
        return self._heap[0]

    def is_empty(self) -> bool:
        return not self._heap

    def __len__(self) -> int:
        return len(self._heap)

    def __repr__(self) -> str:
        return f"MinHeap({self._heap!r})"
