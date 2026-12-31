"""Longest increasing subsequence length (O(n log n))."""

from __future__ import annotations

from bisect import bisect_left
from typing import Sequence


def lis_length(nums: Sequence[float]) -> int:
    tails: list[float] = []
    for num in nums:
        pos = bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)
