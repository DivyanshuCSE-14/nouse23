"""Prim's minimum spanning tree algorithm."""

from __future__ import annotations

import heapq
from itertools import count
from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def prim_mst(graph: Graph[T], start: T | None = None) -> list[tuple[T, T, float]]:
    if graph.directed:
        raise ValueError("Prim MST requires an undirected graph")
    vertices = graph.vertices()
    if not vertices:
        return []
    root = start if start is not None else vertices[0]
    visited: set[T] = {root}
    counter = count()
    heap: list[tuple[float, int, T, T]] = []
    for nbr, w in graph.neighbors(root).items():
        heapq.heappush(heap, (w, next(counter), root, nbr))
    mst: list[tuple[T, T, float]] = []
    while heap:
        w, _, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst.append((u, v, w))
        for nbr, nw in graph.neighbors(v).items():
            if nbr not in visited:
                heapq.heappush(heap, (nw, next(counter), v, nbr))
    return mst
