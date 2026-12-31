"""Binary max-heap implementation."""

from __future__ import annotations

from typing import Generic, Iterable, TypeVar

T = TypeVar("T")


class MaxHeap(Generic[T]):
    """A binary max-heap where the largest item is always at the root."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._data: list[T] = []
        if items is not None:
            for item in items:
                self.push(item)

    def push(self, item: T) -> None:
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> T:
        if not self._data:
            raise IndexError("pop from empty MaxHeap")
        if len(self._data) == 1:
            return self._data.pop()
        root = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return root

    def peek(self) -> T:
        if not self._data:
            raise IndexError("peek from empty MaxHeap")
        return self._data[0]

    def is_empty(self) -> bool:
        return not self._data

    def _sift_up(self, idx: int) -> None:
        while idx > 0:
            parent = (idx - 1) // 2
            if self._data[idx] > self._data[parent]:  # type: ignore[operator]
                self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx: int) -> None:
        n = len(self._data)
        while True:
            largest = idx
            left = 2 * idx + 1
            right = 2 * idx + 2
            if left < n and self._data[left] > self._data[largest]:  # type: ignore[operator]
                largest = left
            if right < n and self._data[right] > self._data[largest]:  # type: ignore[operator]
                largest = right
            if largest == idx:
                break
            self._data[idx], self._data[largest] = self._data[largest], self._data[idx]
            idx = largest

    def __len__(self) -> int:
        return len(self._data)

    def __repr__(self) -> str:
        return f"MaxHeap({self._data!r})"
