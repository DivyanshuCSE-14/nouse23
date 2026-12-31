"""Disjoint Set Union (Union-Find) with path compression and union by rank."""

from __future__ import annotations

from typing import Generic, Hashable, Iterable, TypeVar

T = TypeVar("T", bound=Hashable)


class DisjointSet(Generic[T]):
    """Tracks disjoint partitions with near-constant amortized union and find."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._parent: dict[T, T] = {}
        self._rank: dict[T, int] = {}
        if items is not None:
            for item in items:
                self.make_set(item)

    def make_set(self, item: T) -> None:
        if item not in self._parent:
            self._parent[item] = item
            self._rank[item] = 0

    def find(self, item: T) -> T:
        if item not in self._parent:
            raise KeyError(f"item {item!r} not in DisjointSet")
        if self._parent[item] != item:
            self._parent[item] = self.find(self._parent[item])
        return self._parent[item]

    def union(self, a: T, b: T) -> bool:
        self.make_set(a)
        self.make_set(b)
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self._rank[root_a] < self._rank[root_b]:
            self._parent[root_a] = root_b
        elif self._rank[root_a] > self._rank[root_b]:
            self._parent[root_b] = root_a
        else:
            self._parent[root_b] = root_a
            self._rank[root_a] += 1
        return True

    def connected(self, a: T, b: T) -> bool:
        return self.find(a) == self.find(b)
