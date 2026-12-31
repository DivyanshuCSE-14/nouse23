"""LSD radix sort for non-negative integers."""

from __future__ import annotations

from typing import Iterable


def radix_sort(items: Iterable[int]) -> list[int]:
    """Return a sorted list of non-negative integers using LSD radix sort."""
    arr = list(items)
    if not arr:
        return []
    if any(x < 0 for x in arr):
        raise ValueError("radix_sort only supports non-negative integers")
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        buckets: list[list[int]] = [[] for _ in range(10)]
        for num in arr:
            buckets[(num // exp) % 10].append(num)
        arr = [num for bucket in buckets for num in bucket]
        exp *= 10
    return arr
