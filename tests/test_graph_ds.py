import unittest

from pykit.data_structures import Graph


class TestGraphDS(unittest.TestCase):
    def test_undirected_graph(self) -> None:
        g: Graph[str] = Graph(directed=False)
        g.add_edge("A", "B", 3.0)
        g.add_edge("B", "C", 2.0)
        self.assertEqual(len(g), 3)
        self.assertEqual(g.neighbors("B"), {"A": 3.0, "C": 2.0})
        self.assertEqual(len(g.edges()), 2)

    def test_directed_graph(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B", 1.0)
        self.assertEqual(g.neighbors("B"), {})
        self.assertEqual(g.edges(), [("A", "B", 1.0)])
