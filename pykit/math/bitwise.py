"""Bit manipulation utilities."""

from __future__ import annotations


def is_power_of_two(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


def count_set_bits(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return n.bit_count()
