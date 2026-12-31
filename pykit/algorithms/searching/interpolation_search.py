"""Interpolation search for sorted numeric sequences."""

from __future__ import annotations

from typing import Sequence


def interpolation_search(items: Sequence[float], target: float) -> int:
    """Return index of target in a sorted numeric sequence, or -1 if missing."""
    low, high = 0, len(items) - 1
    while low <= high and items[low] <= target <= items[high]:
        if items[low] == items[high]:
            return low if items[low] == target else -1
        pos = low + int((target - items[low]) * (high - low) / (items[high] - items[low]))
        if items[pos] == target:
            return pos
        if items[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1
