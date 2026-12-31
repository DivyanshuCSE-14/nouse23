"""Rational fraction simplification."""

from __future__ import annotations

from math import gcd


def simplify_fraction(num: int, den: int) -> tuple[int, int]:
    if den == 0:
        raise ZeroDivisionError("denominator cannot be zero")
    if den < 0:
        num, den = -num, -den
    g = gcd(num, den)
    return (num // g, den // g)
