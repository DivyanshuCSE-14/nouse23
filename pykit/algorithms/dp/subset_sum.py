"""Subset sum dynamic programming solver."""

from __future__ import annotations

from typing import Sequence


def subset_sum(nums: Sequence[int], target: int) -> bool:
    if target < 0:
        return False
    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
    return dp[target]
