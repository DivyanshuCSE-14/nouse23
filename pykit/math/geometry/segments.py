"""2D orientation and segment intersection."""

from __future__ import annotations

Point2D = tuple[float, float]


def _cross(o: Point2D, a: Point2D, b: Point2D) -> float:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _on_segment(a: Point2D, b: Point2D, p: Point2D) -> bool:
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def segments_intersect(p1: Point2D, p2: Point2D, q1: Point2D, q2: Point2D) -> bool:
    d1 = _cross(p1, p2, q1)
    d2 = _cross(p1, p2, q2)
    d3 = _cross(q1, q2, p1)
    d4 = _cross(q1, q2, p2)
    if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)):
        return True
    return (
        (d1 == 0 and _on_segment(p1, p2, q1))
        or (d2 == 0 and _on_segment(p1, p2, q2))
        or (d3 == 0 and _on_segment(q1, q2, p1))
        or (d4 == 0 and _on_segment(q1, q2, p2))
    )
