"""Binary search algorithm."""

from __future__ import annotations

from typing import Sequence, TypeVar

T = TypeVar("T")


def binary_search(items: Sequence[T], target: T) -> int:
    """Return the index of target in a sorted sequence, or -1 if absent."""
    left, right = 0, len(items) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:  # type: ignore[operator]
            left = mid + 1
        else:
            right = mid - 1
    return -1
