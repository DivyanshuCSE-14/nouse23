"""Common integer sequence generators."""

from __future__ import annotations

from typing import Iterator


def collatz_sequence(n: int) -> list[int]:
    if n <= 0:
        raise ValueError("n must be positive")
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return seq


def triangular_numbers(count: int) -> Iterator[int]:
    for k in range(1, count + 1):
        yield k * (k + 1) // 2
