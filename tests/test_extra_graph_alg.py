import unittest

from pykit.algorithms.graph import (
    connected_components,
    floyd_warshall,
    has_cycle,
    is_bipartite,
    prim_mst,
    shortest_path,
)
from pykit.data_structures import Graph


class TestExtraGraphAlg(unittest.TestCase):
    def test_extra_graph_algorithms(self) -> None:
        g: Graph[str] = Graph(directed=False)
        g.add_edge("A", "B", 1)
        g.add_edge("B", "C", 2)
        g.add_edge("C", "D", 3)
        self.assertEqual(sum(w for _, _, w in prim_mst(g)), 6)
        self.assertEqual(floyd_warshall(g)["A"]["D"], 6)
        self.assertFalse(has_cycle(g))
        self.assertTrue(is_bipartite(g))
        self.assertEqual(len(connected_components(g)), 1)
        self.assertEqual(shortest_path(g, "A", "D"), ["A", "B", "C", "D"])
