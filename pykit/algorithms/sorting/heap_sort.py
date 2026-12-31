"""Heap sort algorithm."""

from __future__ import annotations

import heapq
from typing import Iterable, TypeVar

T = TypeVar("T")


def heap_sort(items: Iterable[T]) -> list[T]:
    """Return a new list sorted using a binary heap."""
    heap = list(items)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]
