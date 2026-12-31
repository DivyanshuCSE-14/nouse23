"""Breadth-first search traversal."""

from __future__ import annotations

from collections import deque
from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def bfs(graph: Graph[T], start: T) -> list[T]:
    """Return vertices visited in breadth-first order starting from start."""
    visited: set[T] = {start}
    order: list[T] = []
    queue: deque[T] = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order
