"""Polygon area via shoelace formula."""

from __future__ import annotations

from typing import Sequence

Point2D = tuple[float, float]


def polygon_area(points: Sequence[Point2D]) -> float:
    n = len(points)
    if n < 3:
        return 0.0
    total = 0.0
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        total += x1 * y2 - x2 * y1
    return abs(total) / 2.0
