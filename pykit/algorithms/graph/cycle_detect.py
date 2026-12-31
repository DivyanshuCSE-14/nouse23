"""Cycle detection for directed and undirected graphs."""

from __future__ import annotations

from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def has_cycle(graph: Graph[T]) -> bool:
    if graph.directed:
        state: dict[T, int] = {}

        def dfs(u: T) -> bool:
            state[u] = 1
            for v in graph.neighbors(u):
                st = state.get(v, 0)
                if st == 1 or (st == 0 and dfs(v)):
                    return True
            state[u] = 2
            return False

        return any(state.get(v, 0) == 0 and dfs(v) for v in graph.vertices())

    visited: set[T] = set()

    def dfs_u(u: T, parent: T | None) -> bool:
        visited.add(u)
        for v in graph.neighbors(u):
            if v not in visited:
                if dfs_u(v, u):
                    return True
            elif v != parent:
                return True
        return False

    return any(v not in visited and dfs_u(v, None) for v in graph.vertices())
