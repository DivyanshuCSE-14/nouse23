"""Sparse table for static O(1) range minimum queries."""

from __future__ import annotations

from typing import Sequence


class SparseTable:
    """Answers RMQ [left, right] in O(1) time after O(n log n) preprocessing."""

    def __init__(self, values: Sequence[float]) -> None:
        if not values:
            raise ValueError("values must be non-empty")
        n = len(values)
        self._logs = [0] * (n + 1)
        for i in range(2, n + 1):
            self._logs[i] = self._logs[i // 2] + 1
        k_max = self._logs[n] + 1
        self._table: list[list[float]] = [list(values)]
        for k in range(1, k_max):
            prev = self._table[k - 1]
            span = 1 << (k - 1)
            curr = [min(prev[i], prev[i + span]) for i in range(n - (1 << k) + 1)]
            self._table.append(curr)

    def query_min(self, left: int, right: int) -> float:
        if left > right:
            raise ValueError("left must be <= right")
        k = self._logs[right - left + 1]
        return min(self._table[k][left], self._table[k][right - (1 << k) + 1])
