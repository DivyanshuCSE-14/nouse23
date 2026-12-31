"""Quickselect algorithm for order statistics."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def quickselect(items: Iterable[T], k: int) -> T:
    arr = list(items)
    if not (0 <= k < len(arr)):
        raise IndexError("k out of range")
    while True:
        pivot = arr[len(arr) // 2]
        lows = [x for x in arr if x < pivot]  # type: ignore[operator]
        highs = [x for x in arr if x > pivot]  # type: ignore[operator]
        pivots = [x for x in arr if x == pivot]
        if k < len(lows):
            arr = lows
        elif k < len(lows) + len(pivots):
            return pivot
        else:
            k -= len(lows) + len(pivots)
            arr = highs
