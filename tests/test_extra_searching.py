import unittest

from pykit.algorithms.searching import (
    bisect_left,
    bisect_right,
    max_subarray_sum,
    quickselect,
    ternary_search,
    two_sum,
)


class TestExtraSearching(unittest.TestCase):
    def test_searching_helpers(self) -> None:
        arr = [1, 2, 2, 2, 5, 8]
        self.assertEqual(ternary_search(arr, 5), 4)
        self.assertEqual(ternary_search(arr, 9), -1)
        self.assertEqual(bisect_left(arr, 2), 1)
        self.assertEqual(bisect_right(arr, 2), 4)
        self.assertEqual(quickselect([9, 3, 7, 1, 5], 2), 5)
        self.assertEqual(two_sum([2, 7, 11, 15], 9), (0, 1))
        self.assertEqual(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
