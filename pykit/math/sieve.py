"""Sieve of Eratosthenes prime generator."""

from __future__ import annotations


def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Return all prime numbers up to and including limit."""
    if limit < 2:
        return []
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    p = 2
    while p * p <= limit:
        if is_p[p]:
            for multiple in range(p * p, limit + 1, p):
                is_p[multiple] = False
        p += 1
    return [num for num, flag in enumerate(is_p) if flag]
