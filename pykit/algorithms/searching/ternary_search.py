"""Ternary search on a sorted sequence."""

from __future__ import annotations

from typing import Sequence, TypeVar

T = TypeVar("T")


def ternary_search(items: Sequence[T], target: T) -> int:
    left, right = 0, len(items) - 1
    while left <= right:
        third = (right - left) // 3
        mid1 = left + third
        mid2 = right - third
        if items[mid1] == target:
            return mid1
        if items[mid2] == target:
            return mid2
        if target < items[mid1]:  # type: ignore[operator]
            right = mid1 - 1
        elif target > items[mid2]:  # type: ignore[operator]
            left = mid2 + 1
        else:
            left = mid1 + 1
            right = mid2 - 1
    return -1
