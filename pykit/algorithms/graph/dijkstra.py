"""Dijkstra's shortest path algorithm."""

from __future__ import annotations

import heapq
from itertools import count
from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def dijkstra(graph: Graph[T], start: T) -> dict[T, float]:
    """Compute shortest distances from start to all reachable vertices (non-negative weights)."""
    distances: dict[T, float] = {v: float("inf") for v in graph.vertices()}
    distances[start] = 0.0
    counter = count()
    heap: list[tuple[float, int, T]] = [(0.0, next(counter), start)]
    while heap:
        dist, _, node = heapq.heappop(heap)
        if dist > distances[node]:
            continue
        for neighbor, weight in graph.neighbors(node).items():
            if weight < 0:
                raise ValueError("Dijkstra does not support negative edge weights")
            new_dist = dist + weight
            if new_dist < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, next(counter), neighbor))
    return distances
