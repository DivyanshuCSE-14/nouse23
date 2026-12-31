"""Quick sort algorithm."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def quick_sort(items: Iterable[T]) -> list[T]:
    """Return a new list sorted using three-way quick sort."""
    arr = list(items)
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    less = [x for x in arr if x < pivot]  # type: ignore[operator]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]  # type: ignore[operator]
    return quick_sort(less) + equal + quick_sort(greater)
