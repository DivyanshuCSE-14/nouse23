"""Integer and Newton-Raphson square root helpers."""

from __future__ import annotations

import math


def is_perfect_square(n: int) -> bool:
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n


def sqrt_newton(x: float, tol: float = 1e-10) -> float:
    if x < 0:
        raise ValueError("x must be non-negative")
    if x == 0:
        return 0.0
    guess = x
    while True:
        nxt = 0.5 * (guess + x / guess)
        if abs(nxt - guess) < tol:
            return nxt
        guess = nxt
