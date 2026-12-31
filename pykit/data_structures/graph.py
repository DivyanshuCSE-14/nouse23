"""Weighted directed/undirected graph backed by an adjacency list."""

from __future__ import annotations

from typing import Generic, Hashable, TypeVar

T = TypeVar("T", bound=Hashable)


class Graph(Generic[T]):
    """Adjacency-list graph supporting optional direction and edge weights."""

    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self._adj: dict[T, dict[T, float]] = {}

    def add_vertex(self, vertex: T) -> None:
        self._adj.setdefault(vertex, {})

    def add_edge(self, src: T, dst: T, weight: float = 1.0) -> None:
        self.add_vertex(src)
        self.add_vertex(dst)
        self._adj[src][dst] = weight
        if not self.directed:
            self._adj[dst][src] = weight

    def neighbors(self, vertex: T) -> dict[T, float]:
        return dict(self._adj.get(vertex, {}))

    def vertices(self) -> list[T]:
        return list(self._adj.keys())

    def edges(self) -> list[tuple[T, T, float]]:
        result: list[tuple[T, T, float]] = []
        seen: set[tuple[T, T]] = set()
        for u, nbrs in self._adj.items():
            for v, w in nbrs.items():
                if not self.directed and (v, u) in seen:
                    continue
                seen.add((u, v))
                result.append((u, v, w))
        return result

    def __len__(self) -> int:
        return len(self._adj)
