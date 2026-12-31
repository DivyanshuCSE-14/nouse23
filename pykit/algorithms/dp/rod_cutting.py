"""Rod cutting dynamic programming optimizer."""

from __future__ import annotations

from typing import Sequence


def rod_cutting(prices: Sequence[int]) -> int:
    n = len(prices)
    dp = [0] * (n + 1)
    for length in range(1, n + 1):
        dp[length] = max(prices[cut - 1] + dp[length - cut] for cut in range(1, length + 1))
    return dp[n]
