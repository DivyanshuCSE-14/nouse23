"""Fenwick Tree (Binary Indexed Tree) for prefix sums."""

from __future__ import annotations

from typing import Sequence


class FenwickTree:
    """Supports O(log n) point updates and prefix/range sum queries."""

    def __init__(self, values: Sequence[int | float]) -> None:
        self._n = len(values)
        self._tree = [0.0] * (self._n + 1)
        for i, v in enumerate(values):
            self.add(i, v)

    def add(self, index: int, delta: float) -> None:
        i = index + 1
        while i <= self._n:
            self._tree[i] += delta
            i += i & -i

    def prefix_sum(self, index: int) -> float:
        i = index + 1
        total = 0.0
        while i > 0:
            total += self._tree[i]
            i -= i & -i
        return total

    def range_sum(self, left: int, right: int) -> float:
        if left > right:
            return 0.0
        return self.prefix_sum(right) - (self.prefix_sum(left - 1) if left > 0 else 0.0)
