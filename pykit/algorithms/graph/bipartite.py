"""Bipartiteness check via BFS two-coloring."""

from __future__ import annotations

from collections import deque
from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def is_bipartite(graph: Graph[T]) -> bool:
    color: dict[T, int] = {}
    for start in graph.vertices():
        if start in color:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in graph.neighbors(u):
                if v not in color:
                    color[v] = 1 - color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    return False
    return True
