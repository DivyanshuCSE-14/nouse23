"""Comb sort algorithm."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def comb_sort(items: Iterable[T]) -> list[T]:
    arr = list(items)
    n = len(arr)
    gap = n
    swapped = True
    while gap > 1 or swapped:
        gap = max(1, int(gap / 1.3))
        swapped = False
        for i in range(0, n - gap):
            if arr[i] > arr[i + gap]:  # type: ignore[operator]
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
    return arr
