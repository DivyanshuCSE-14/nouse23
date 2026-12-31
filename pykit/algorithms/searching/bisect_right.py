"""Upper-bound binary search."""

from __future__ import annotations

from typing import Sequence, TypeVar

T = TypeVar("T")


def bisect_right(items: Sequence[T], target: T) -> int:
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if target < items[mid]:  # type: ignore[operator]
            hi = mid
        else:
            lo = mid + 1
    return lo
