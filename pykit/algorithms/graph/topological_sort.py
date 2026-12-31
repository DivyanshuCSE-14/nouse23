"""Kahn's topological sort for directed acyclic graphs."""

from __future__ import annotations

from collections import deque
from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def topological_sort(graph: Graph[T]) -> list[T]:
    """Return a topological ordering of a DAG, raising ValueError if a cycle exists."""
    if not graph.directed:
        raise ValueError("Topological sort requires a directed graph")
    in_degree: dict[T, int] = {v: 0 for v in graph.vertices()}
    for u in graph.vertices():
        for v in graph.neighbors(u):
            in_degree[v] = in_degree.get(v, 0) + 1
    queue: deque[T] = deque(v for v, deg in in_degree.items() if deg == 0)
    order: list[T] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.neighbors(node):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(in_degree):
        raise ValueError("Graph contains a cycle")
    return order
