"""Floyd-Warshall all-pairs shortest path algorithm."""

from __future__ import annotations

from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def floyd_warshall(graph: Graph[T]) -> dict[T, dict[T, float]]:
    verts = graph.vertices()
    dist: dict[T, dict[T, float]] = {u: {v: float("inf") for v in verts} for u in verts}
    for u in verts:
        dist[u][u] = 0.0
        for v, w in graph.neighbors(u).items():
            dist[u][v] = min(dist[u][v], w)
    for k in verts:
        for i in verts:
            for j in verts:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
