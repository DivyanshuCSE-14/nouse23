"""Depth-first search traversal."""

from __future__ import annotations

from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def dfs(graph: Graph[T], start: T) -> list[T]:
    """Return vertices visited in iterative depth-first order starting from start."""
    visited: set[T] = set()
    order: list[T] = []
    stack: list[T] = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor in reversed(list(graph.neighbors(node))):
            if neighbor not in visited:
                stack.append(neighbor)
    return order
