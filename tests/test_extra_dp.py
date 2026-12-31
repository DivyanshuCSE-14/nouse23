import unittest

from pykit.algorithms.dp import climb_stairs, edit_distance, lis_length, rod_cutting, subset_sum


class TestExtraDP(unittest.TestCase):
    def test_extra_dp(self) -> None:
        self.assertEqual(lis_length([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(edit_distance("sunday", "saturday"), 3)
        self.assertTrue(subset_sum([3, 34, 4, 12, 5, 2], 9))
        self.assertFalse(subset_sum([3, 34, 4], 5))
        self.assertEqual(climb_stairs(5), 8)
        self.assertEqual(rod_cutting([1, 5, 8, 9, 10, 17, 17, 20]), 22)
