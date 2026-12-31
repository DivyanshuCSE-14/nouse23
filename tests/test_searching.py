import unittest

from pykit.algorithms.searching import (
    binary_search,
    exponential_search,
    interpolation_search,
    jump_search,
    linear_search,
)


class TestSearching(unittest.TestCase):
    def test_all_searches(self) -> None:
        data = [2, 4, 6, 8, 10, 12, 14, 16, 18]
        for fn in (linear_search, binary_search, jump_search, interpolation_search, exponential_search):
            self.assertEqual(fn(data, 2), 0)
            self.assertEqual(fn(data, 10), 4)
            self.assertEqual(fn(data, 18), 8)
            self.assertEqual(fn(data, 11), -1)
            self.assertEqual(fn([], 1), -1)
