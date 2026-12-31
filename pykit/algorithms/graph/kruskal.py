"""Kruskal's minimum spanning tree algorithm."""

from __future__ import annotations

from typing import Hashable, TypeVar

from pykit.data_structures.disjoint_set import DisjointSet
from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def kruskal_mst(graph: Graph[T]) -> list[tuple[T, T, float]]:
    """Return edges of a minimum spanning tree for an undirected graph."""
    if graph.directed:
        raise ValueError("Kruskal MST requires an undirected graph")
    dsu = DisjointSet(graph.vertices())
    mst: list[tuple[T, T, float]] = []
    for u, v, w in sorted(graph.edges(), key=lambda e: e[2]):
        if dsu.union(u, v):
            mst.append((u, v, w))
    return mst
