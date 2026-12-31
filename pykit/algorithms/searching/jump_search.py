"""Jump search algorithm."""

from __future__ import annotations

import math
from typing import Sequence, TypeVar

T = TypeVar("T")


def jump_search(items: Sequence[T], target: T) -> int:
    """Search a sorted sequence by jumping sqrt(n) steps at a time."""
    n = len(items)
    if n == 0:
        return -1
    step = math.isqrt(n) or 1
    prev = 0
    while prev < n and items[min(step, n) - 1] < target:  # type: ignore[operator]
        prev = step
        step += math.isqrt(n) or 1
        if prev >= n:
            return -1
    for idx in range(prev, min(step, n)):
        if items[idx] == target:
            return idx
    return -1
