import unittest

from pykit.algorithms.graph import bellman_ford, bfs, dfs, dijkstra, kruskal_mst, topological_sort
from pykit.data_structures import Graph


class TestGraphAlgorithms(unittest.TestCase):
    def test_traversals_and_shortest_paths(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B", 1)
        g.add_edge("A", "C", 4)
        g.add_edge("B", "C", 2)
        g.add_edge("C", "D", 1)
        self.assertEqual(bfs(g, "A"), ["A", "B", "C", "D"])
        self.assertEqual(dfs(g, "A"), ["A", "B", "C", "D"])
        self.assertEqual(dijkstra(g, "A"), {"A": 0.0, "B": 1.0, "C": 3.0, "D": 4.0})
        self.assertEqual(bellman_ford(g, "A"), {"A": 0.0, "B": 1.0, "C": 3.0, "D": 4.0})
        self.assertEqual(topological_sort(g), ["A", "B", "C", "D"])

    def test_kruskal_mst(self) -> None:
        g: Graph[str] = Graph(directed=False)
        g.add_edge("A", "B", 4)
        g.add_edge("A", "C", 1)
        g.add_edge("C", "B", 2)
        mst = kruskal_mst(g)
        self.assertEqual(sum(w for _, _, w in mst), 3)
