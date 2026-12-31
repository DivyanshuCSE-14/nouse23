"""Flatten nested lists/tuples."""

from __future__ import annotations

from typing import Any, Iterable


def flatten(items: Iterable[Any], depth: int | None = None) -> list[Any]:
    result: list[Any] = []
    for item in items:
        if isinstance(item, (list, tuple)) and (depth is None or depth > 0):
            next_depth = None if depth is None else depth - 1
            result.extend(flatten(item, depth=next_depth))
        else:
            result.append(item)
    return result
