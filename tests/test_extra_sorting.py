import unittest

from pykit.algorithms.sorting import (
    bucket_sort,
    cocktail_sort,
    comb_sort,
    cycle_sort,
    gnome_sort,
    pancake_sort,
    shell_sort,
)


class TestExtraSorting(unittest.TestCase):
    def test_extra_sorts(self) -> None:
        data = [7, 2, 9, 1, 5, 3, 8, 4, 6, 0]
        expected = sorted(data)
        for fn in (shell_sort, cocktail_sort, comb_sort, gnome_sort, cycle_sort, pancake_sort, bucket_sort):
            self.assertEqual(fn(data), expected, msg=fn.__name__)
