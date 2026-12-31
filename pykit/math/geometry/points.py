"""2D point metrics."""

from __future__ import annotations

import math

Point2D = tuple[float, float]


def euclidean_distance(a: Point2D, b: Point2D) -> float:
    return math.hypot(b[0] - a[0], b[1] - a[1])


def manhattan_distance(a: Point2D, b: Point2D) -> float:
    return abs(b[0] - a[0]) + abs(b[1] - a[1])


def midpoint(a: Point2D, b: Point2D) -> Point2D:
    return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)
