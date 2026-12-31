"""Kadane's maximum contiguous subarray sum algorithm."""

from __future__ import annotations

from typing import Sequence


def max_subarray_sum(nums: Sequence[float]) -> float:
    if not nums:
        raise ValueError("nums must be non-empty")
    curr = best = nums[0]
    for num in nums[1:]:
        curr = max(num, curr + num)
        best = max(best, curr)
    return best
