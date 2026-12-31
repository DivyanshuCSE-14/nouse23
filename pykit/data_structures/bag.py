"""Multiset (bag) implementation."""

from __future__ import annotations

from collections import Counter
from typing import Generic, Hashable, Iterable, TypeVar

T = TypeVar("T", bound=Hashable)


class Bag(Generic[T]):
    """Unordered collection tracking element multiplicities."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._counts: Counter[T] = Counter(items)

    def add(self, item: T, count: int = 1) -> None:
        self._counts[item] += count

    def count(self, item: T) -> int:
        return self._counts[item]

    def remove(self, item: T, count: int = 1) -> None:
        new_val = self._counts[item] - count
        if new_val <= 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = new_val

    def __len__(self) -> int:
        return sum(self._counts.values())
