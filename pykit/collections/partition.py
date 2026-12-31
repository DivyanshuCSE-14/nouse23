"""Partition items into matching and non-matching lists."""

from __future__ import annotations

from typing import Callable, Iterable, TypeVar

T = TypeVar("T")


def partition(items: Iterable[T], predicate: Callable[[T], bool]) -> tuple[list[T], list[T]]:
    truthy: list[T] = []
    falsy: list[T] = []
    for item in items:
        (truthy if predicate(item) else falsy).append(item)
    return truthy, falsy
