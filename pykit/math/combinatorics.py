"""Combinatorics helpers."""

from __future__ import annotations

import math


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return math.factorial(n)


def ncr(n: int, r: int) -> int:
    """Return binomial coefficient C(n, r)."""
    if r < 0 or r > n:
        return 0
    return math.comb(n, r)


def npr(n: int, r: int) -> int:
    """Return permutation count P(n, r)."""
    if r < 0 or r > n:
        return 0
    return math.perm(n, r)
