"""Counting sort for integers."""

from __future__ import annotations

from typing import Iterable


def counting_sort(items: Iterable[int]) -> list[int]:
    """Return a sorted list of integers using counting sort."""
    arr = list(items)
    if not arr:
        return []
    min_val, max_val = min(arr), max(arr)
    counts = [0] * (max_val - min_val + 1)
    for num in arr:
        counts[num - min_val] += 1
    result: list[int] = []
    for offset, count in enumerate(counts):
        result.extend([offset + min_val] * count)
    return result
