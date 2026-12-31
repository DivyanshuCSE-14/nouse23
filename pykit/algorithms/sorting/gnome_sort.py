"""Gnome sort algorithm."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def gnome_sort(items: Iterable[T]) -> list[T]:
    arr = list(items)
    idx = 0
    while idx < len(arr):
        if idx == 0 or arr[idx] >= arr[idx - 1]:  # type: ignore[operator]
            idx += 1
        else:
            arr[idx], arr[idx - 1] = arr[idx - 1], arr[idx]
            idx -= 1
    return arr
