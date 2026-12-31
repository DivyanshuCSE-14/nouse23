"""Double-ended queue implementation."""

from __future__ import annotations

from collections import deque as _deque
from typing import Generic, Iterable, Iterator, TypeVar

T = TypeVar("T")


class Deque(Generic[T]):
    """A double-ended queue supporting O(1) push and pop on both ends."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._items: _deque[T] = _deque(items) if items is not None else _deque()

    def push_front(self, item: T) -> None:
        self._items.appendleft(item)

    def push_back(self, item: T) -> None:
        self._items.append(item)

    def pop_front(self) -> T:
        if not self._items:
            raise IndexError("pop_front from empty deque")
        return self._items.popleft()

    def pop_back(self) -> T:
        if not self._items:
            raise IndexError("pop_back from empty deque")
        return self._items.pop()

    def peek_front(self) -> T:
        if not self._items:
            raise IndexError("peek_front from empty deque")
        return self._items[0]

    def peek_back(self) -> T:
        if not self._items:
            raise IndexError("peek_back from empty deque")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def __repr__(self) -> str:
        return f"Deque({list(self._items)!r})"
