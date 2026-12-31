"""Connected components for undirected graphs."""

from __future__ import annotations

from typing import Hashable, TypeVar

from pykit.data_structures.graph import Graph

T = TypeVar("T", bound=Hashable)


def connected_components(graph: Graph[T]) -> list[set[T]]:
    visited: set[T] = set()
    components: list[set[T]] = []
    for start in graph.vertices():
        if start in visited:
            continue
        comp: set[T] = set()
        stack = [start]
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            comp.add(node)
            for nbr in graph.neighbors(node):
                if nbr not in visited:
                    stack.append(nbr)
        components.append(comp)
    return components
