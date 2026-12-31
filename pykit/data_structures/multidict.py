"""Dictionary storing a list of values per key."""

from __future__ import annotations

from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class MultiDict(Generic[K, V]):
    """Maps each key to one or more values."""

    def __init__(self) -> None:
        self._data: dict[K, list[V]] = {}

    def add(self, key: K, value: V) -> None:
        self._data.setdefault(key, []).append(value)

    def get_all(self, key: K) -> list[V]:
        return list(self._data.get(key, []))

    def get_first(self, key: K, default: V | None = None) -> V | None:
        vals = self._data.get(key)
        return vals[0] if vals else default

    def __len__(self) -> int:
        return sum(len(v) for v in self._data.values())
