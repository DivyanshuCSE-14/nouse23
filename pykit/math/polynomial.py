"""Polynomial evaluation using Horner's method."""

from __future__ import annotations

from typing import Sequence


def eval_polynomial(coeffs: Sequence[float], x: float) -> float:
    """Evaluate c0*x^n + ... + cn at x."""
    acc = 0.0
    for c in coeffs:
        acc = acc * x + c
    return acc
