"""Least Frequently Used (LFU) cache."""

from __future__ import annotations

from collections import OrderedDict, defaultdict
from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class LFUCache(Generic[K, V]):
    """Evicts the least frequently used key (LRU tie-breaker)."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self._capacity = capacity
        self._values: dict[K, V] = {}
        self._freqs: dict[K, int] = {}
        self._buckets: dict[int, OrderedDict[K, None]] = defaultdict(OrderedDict)
        self._min_freq = 0

    def _touch(self, key: K) -> None:
        freq = self._freqs[key]
        del self._buckets[freq][key]
        if not self._buckets[freq]:
            del self._buckets[freq]
            if self._min_freq == freq:
                self._min_freq += 1
        self._freqs[key] = freq + 1
        self._buckets[freq + 1][key] = None

    def get(self, key: K, default: V | None = None) -> V | None:
        if key not in self._values:
            return default
        self._touch(key)
        return self._values[key]

    def put(self, key: K, value: V) -> None:
        if key in self._values:
            self._values[key] = value
            self._touch(key)
            return
        if len(self._values) >= self._capacity:
            evict_key, _ = self._buckets[self._min_freq].popitem(last=False)
            if not self._buckets[self._min_freq]:
                del self._buckets[self._min_freq]
            del self._values[evict_key]
            del self._freqs[evict_key]
        self._values[key] = value
        self._freqs[key] = 1
        self._buckets[1][key] = None
        self._min_freq = 1

    def __len__(self) -> int:
        return len(self._values)
