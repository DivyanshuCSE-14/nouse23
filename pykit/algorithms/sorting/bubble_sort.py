"""Bubble sort algorithm."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def bubble_sort(items: Iterable[T]) -> list[T]:
    """Return a new list sorted with bubble sort (with early exit)."""
    arr = list(items)
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:  # type: ignore[operator]
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr
