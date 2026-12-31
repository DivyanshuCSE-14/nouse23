"""Pancake sort algorithm."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def pancake_sort(items: Iterable[T]) -> list[T]:
    arr = list(items)
    for size in range(len(arr), 1, -1):
        max_idx = max(range(size), key=arr.__getitem__)
        if max_idx == size - 1:
            continue
        if max_idx > 0:
            arr[: max_idx + 1] = reversed(arr[: max_idx + 1])
        arr[:size] = reversed(arr[:size])
    return arr
