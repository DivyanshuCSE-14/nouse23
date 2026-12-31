"""Deduplicate iterables while preserving first-seen order."""

from __future__ import annotations

from typing import Callable, Hashable, Iterable, TypeVar

T = TypeVar("T")


def unique(items: Iterable[T], key: Callable[[T], Hashable] | None = None) -> list[T]:
    seen: set[Hashable] = set()
    result: list[T] = []
    for item in items:
        marker = key(item) if key is not None else item
        if marker not in seen:
            seen.add(marker)  # type: ignore[arg-type]
            result.append(item)
    return result
