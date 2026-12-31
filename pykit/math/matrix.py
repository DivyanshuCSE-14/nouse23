"""Basic 2D matrix operations."""

from __future__ import annotations

from typing import Sequence

Matrix = list[list[float]]


def transpose(matrix: Sequence[Sequence[float]]) -> Matrix:
    if not matrix:
        return []
    return [list(row) for row in zip(*matrix)]


def matmul(a: Sequence[Sequence[float]], b: Sequence[Sequence[float]]) -> Matrix:
    if not a or not b:
        raise ValueError("matrices must be non-empty")
    if len(a[0]) != len(b):
        raise ValueError("incompatible matrix dimensions")
    b_t = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in b_t] for row in a]
