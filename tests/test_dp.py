import unittest

from pykit.algorithms.dp import coin_change, fibonacci, knapsack_01, longest_common_subsequence


class TestDP(unittest.TestCase):
    def test_dp_solvers(self) -> None:
        self.assertEqual(fibonacci(10), 55)
        self.assertEqual(knapsack_01([1, 3, 4], [15, 20, 30], 4), 35)
        lcs = longest_common_subsequence("ABCBDAB", "BDCABA")
        self.assertEqual(len(lcs), 4)
        self.assertIn(lcs, {"BCBA", "BDAB", "BCAB"})
        self.assertEqual(coin_change([1, 5, 10], 18), 5)
        self.assertEqual(coin_change([2], 3), -1)
