"""Bellman-Ford shortest path algorithm."""

from __future__ import annotations

from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def bellman_ford(graph: Graph[T], start: T) -> dict[T, float]:
    """Compute shortest distances from start, detecting negative-weight cycles."""
    vertices = graph.vertices()
    distances: dict[T, float] = {v: float("inf") for v in vertices}
    distances[start] = 0.0
    edges: list[tuple[T, T, float]] = []
    for u in vertices:
        for v, w in graph.neighbors(u).items():
            edges.append((u, v, w))

    for _ in range(len(vertices) - 1):
        updated = False
        for u, v, w in edges:
            if distances[u] + w < distances[v]:
                distances[v] = distances[u] + w
                updated = True
        if not updated:
            break

    for u, v, w in edges:
        if distances[u] + w < distances[v]:
            raise ValueError("Graph contains a negative-weight cycle")
    return distances
