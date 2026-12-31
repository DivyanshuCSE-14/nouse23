"""Minimum coin change dynamic programming solver."""

from __future__ import annotations

from typing import Sequence


def coin_change(coins: Sequence[int], amount: int) -> int:
    """Return the fewest coins needed to make amount, or -1 if impossible."""
    if amount < 0:
        raise ValueError("amount must be non-negative")
    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for total in range(coin, amount + 1):
            dp[total] = min(dp[total], dp[total - coin] + 1)
    return dp[amount] if dp[amount] != inf else -1
