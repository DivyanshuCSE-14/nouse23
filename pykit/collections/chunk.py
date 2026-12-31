"""Split iterables into fixed-size chunks."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def chunk(items: Iterable[T], size: int) -> list[list[T]]:
    if size <= 0:
        raise ValueError("size must be positive")
    arr = list(items)
    return [arr[i : i + size] for i in range(0, len(arr), size)]
