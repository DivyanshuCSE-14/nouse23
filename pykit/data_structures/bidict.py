"""Bidirectional one-to-one dictionary."""

from __future__ import annotations

from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class BiDict(Generic[K, V]):
    """Maintains forward and inverse mappings for unique key/value pairs."""

    def __init__(self) -> None:
        self._fwd: dict[K, V] = {}
        self._inv: dict[V, K] = {}

    def set(self, key: K, value: V) -> None:
        if key in self._fwd:
            del self._inv[self._fwd[key]]
        if value in self._inv:
            del self._fwd[self._inv[value]]
        self._fwd[key] = value
        self._inv[value] = key

    def get(self, key: K, default: V | None = None) -> V | None:
        return self._fwd.get(key, default)

    def get_key(self, value: V, default: K | None = None) -> K | None:
        return self._inv.get(value, default)

    def __len__(self) -> int:
        return len(self._fwd)
