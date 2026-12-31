"""Linear search algorithm."""

from __future__ import annotations

from typing import Sequence, TypeVar

T = TypeVar("T")


def linear_search(items: Sequence[T], target: T) -> int:
    """Return the index of target in items, or -1 if not found."""
    for idx, value in enumerate(items):
        if value == target:
            return idx
    return -1
