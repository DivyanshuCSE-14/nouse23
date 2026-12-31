"""Fixed-capacity circular buffer."""

from __future__ import annotations

from collections import deque
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class CircularBuffer(Generic[T]):
    """Fixed-size ring buffer overwriting the oldest item when full."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._buf: deque[T] = deque(maxlen=capacity)

    def push(self, item: T) -> None:
        self._buf.append(item)

    def pop(self) -> T:
        if not self._buf:
            raise IndexError("pop from empty CircularBuffer")
        return self._buf.popleft()

    def is_full(self) -> bool:
        return len(self._buf) == self._capacity

    def __len__(self) -> int:
        return len(self._buf)

    def __iter__(self) -> Iterator[T]:
        return iter(self._buf)
