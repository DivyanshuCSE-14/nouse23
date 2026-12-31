"""0/1 Knapsack dynamic programming solver."""

from __future__ import annotations

from typing import Sequence


def knapsack_01(weights: Sequence[int], values: Sequence[int], capacity: int) -> int:
    """Return the maximum total value achievable within capacity."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0:
        raise ValueError("capacity must be non-negative")
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]
