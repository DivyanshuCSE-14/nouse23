"""Shortest unweighted path reconstruction using BFS."""

from __future__ import annotations

from collections import deque
from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def shortest_path(graph: Graph[T], start: T, goal: T) -> list[T] | None:
    if start == goal:
        return [start]
    visited: set[T] = {start}
    parent: dict[T, T] = {}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph.neighbors(u):
            if v in visited:
                continue
            visited.add(v)
            parent[v] = u
            if v == goal:
                path = [goal]
                while path[-1] != start:
                    path.append(parent[path[-1]])
                path.reverse()
                return path
            queue.append(v)
    return None
