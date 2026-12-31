"""Dictionary key selection helpers."""

from __future__ import annotations

from typing import Iterable, Mapping, TypeVar

K = TypeVar("K")
V = TypeVar("V")


def pick(mapping: Mapping[K, V], keys: Iterable[K]) -> dict[K, V]:
    wanted = set(keys)
    return {k: v for k, v in mapping.items() if k in wanted}


def omit(mapping: Mapping[K, V], keys: Iterable[K]) -> dict[K, V]:
    excluded = set(keys)
    return {k: v for k, v in mapping.items() if k not in excluded}
