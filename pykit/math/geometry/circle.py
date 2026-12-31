"""Circle formulas."""

from __future__ import annotations

import math


def circle_area(radius: float) -> float:
    if radius < 0:
        raise ValueError("radius must be non-negative")
    return math.pi * radius * radius


def circle_circumference(radius: float) -> float:
    if radius < 0:
        raise ValueError("radius must be non-negative")
    return 2.0 * math.pi * radius
