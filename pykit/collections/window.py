"""Sliding window generator."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def sliding_window(items: Iterable[T], size: int) -> list[list[T]]:
    if size <= 0:
        raise ValueError("size must be positive")
    arr = list(items)
    if size > len(arr):
        return []
    return [arr[i : i + size] for i in range(len(arr) - size + 1)]
