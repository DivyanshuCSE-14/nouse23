"""Bucket sort for numeric sequences."""

from __future__ import annotations

from typing import Iterable


def bucket_sort(items: Iterable[float], buckets: int = 10) -> list[float]:
    arr = list(items)
    if len(arr) <= 1:
        return arr
    min_val, max_val = min(arr), max(arr)
    if min_val == max_val:
        return arr
    span = (max_val - min_val) / buckets
    store: list[list[float]] = [[] for _ in range(buckets)]
    for val in arr:
        idx = min(buckets - 1, int((val - min_val) / span))
        store[idx].append(val)
    result: list[float] = []
    for bucket in store:
        result.extend(sorted(bucket))
    return result
