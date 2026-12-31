"""Cocktail shaker sort algorithm."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def cocktail_sort(items: Iterable[T]) -> list[T]:
    arr = list(items)
    start, end = 0, len(arr) - 1
    swapped = True
    while swapped and start < end:
        swapped = False
        for i in range(start, end):
            if arr[i] > arr[i + 1]:  # type: ignore[operator]
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
        swapped = False
        end -= 1
        for i in range(end - 1, start - 1, -1):
            if arr[i] > arr[i + 1]:  # type: ignore[operator]
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        start += 1
    return arr
