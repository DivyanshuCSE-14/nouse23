"""Exponential search algorithm."""

from __future__ import annotations

from typing import Sequence, TypeVar

T = TypeVar("T")


def exponential_search(items: Sequence[T], target: T) -> int:
    """Find target in a sorted sequence by doubling the search bound."""
    n = len(items)
    if n == 0:
        return -1
    if items[0] == target:
        return 0
    bound = 1
    while bound < n and items[bound] <= target:  # type: ignore[operator]
        bound *= 2
    left, right = bound // 2, min(bound, n - 1)
    while left <= right:
        mid = left + (right - left) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:  # type: ignore[operator]
            left = mid + 1
        else:
            right = mid - 1
    return -1
