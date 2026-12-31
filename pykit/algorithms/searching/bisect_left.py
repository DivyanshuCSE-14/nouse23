"""Lower-bound binary search."""

from __future__ import annotations

from typing import Sequence, TypeVar

T = TypeVar("T")


def bisect_left(items: Sequence[T], target: T) -> int:
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] < target:  # type: ignore[operator]
            lo = mid + 1
        else:
            hi = mid
    return lo
