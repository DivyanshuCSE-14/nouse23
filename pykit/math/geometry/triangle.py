"""Triangle formulas."""

from __future__ import annotations

import math


def triangle_perimeter(a: float, b: float, c: float) -> float:
    return a + b + c


def triangle_area_heron(a: float, b: float, c: float) -> float:
    s = (a + b + c) / 2.0
    val = s * (s - a) * (s - b) * (s - c)
    if val < 0:
        raise ValueError("invalid triangle side lengths")
    return math.sqrt(val)
