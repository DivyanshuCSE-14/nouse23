"""Cycle sort algorithm."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def cycle_sort(items: Iterable[T]) -> list[T]:
    arr = list(items)
    n = len(arr)
    for start in range(n - 1):
        item = arr[start]
        pos = start
        for i in range(start + 1, n):
            if arr[i] < item:  # type: ignore[operator]
                pos += 1
        if pos == start:
            continue
        while item == arr[pos]:
            pos += 1
        arr[pos], item = item, arr[pos]
        while pos != start:
            pos = start
            for i in range(start + 1, n):
                if arr[i] < item:  # type: ignore[operator]
                    pos += 1
            while item == arr[pos]:
                pos += 1
            arr[pos], item = item, arr[pos]
    return arr
