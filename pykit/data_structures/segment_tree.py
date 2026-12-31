"""Iterative segment tree for range sum queries."""

from __future__ import annotations

from typing import Sequence


class SegmentTree:
    """Supports O(log n) point updates and range sum queries [left, right]."""

    def __init__(self, values: Sequence[float]) -> None:
        self._n = len(values)
        self._tree = [0.0] * (2 * self._n)
        for i, v in enumerate(values):
            self._tree[self._n + i] = v
        for i in range(self._n - 1, 0, -1):
            self._tree[i] = self._tree[2 * i] + self._tree[2 * i + 1]

    def update(self, index: int, value: float) -> None:
        pos = self._n + index
        self._tree[pos] = value
        while pos > 1:
            pos //= 2
            self._tree[pos] = self._tree[2 * pos] + self._tree[2 * pos + 1]

    def query(self, left: int, right: int) -> float:
        res = 0.0
        l_idx = left + self._n
        r_idx = right + self._n
        while l_idx <= r_idx:
            if l_idx % 2 == 1:
                res += self._tree[l_idx]
                l_idx += 1
            if r_idx % 2 == 0:
                res += self._tree[r_idx]
                r_idx -= 1
            l_idx //= 2
            r_idx //= 2
        return res
