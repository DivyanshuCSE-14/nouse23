import unittest

from pykit.algorithms.sorting import (
    bubble_sort,
    counting_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    radix_sort,
    selection_sort,
)


class TestSorting(unittest.TestCase):
    def test_all_sorts(self) -> None:
        data = [9, 3, 7, 1, 5, 3, 0, 8, 2, 4, 6]
        expected = sorted(data)
        for fn in (
            bubble_sort,
            selection_sort,
            insertion_sort,
            merge_sort,
            quick_sort,
            heap_sort,
            counting_sort,
            radix_sort,
        ):
            self.assertEqual(fn(data), expected, msg=f"failed for {fn.__name__}")
            self.assertEqual(fn([]), [])
