"""Climbing stairs ways counter."""

from __future__ import annotations


def climb_stairs(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a
