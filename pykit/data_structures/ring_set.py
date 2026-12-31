"""Bounded FIFO deduplication set."""

from __future__ import annotations

from collections import OrderedDict
from typing import Generic, Hashable, TypeVar

T = TypeVar("T", bound=Hashable)


class RingSet(Generic[T]):
    """Tracks up to capacity most recent unique items."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._items: OrderedDict[T, None] = OrderedDict()

    def add(self, item: T) -> bool:
        if item in self._items:
            return False
        self._items[item] = None
        if len(self._items) > self._capacity:
            self._items.popitem(last=False)
        return True

    def __contains__(self, item: object) -> bool:
        return item in self._items

    def __len__(self) -> int:
        return len(self._items)
