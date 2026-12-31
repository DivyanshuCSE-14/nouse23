import unittest

from pykit.data_structures import MaxHeap, MinHeap, PriorityQueue


class TestHeaps(unittest.TestCase):
    def test_min_heap(self) -> None:
        h = MinHeap([5, 1, 3, 2, 4])
        self.assertEqual(h.peek(), 1)
        self.assertEqual([h.pop() for _ in range(5)], [1, 2, 3, 4, 5])

    def test_max_heap(self) -> None:
        h = MaxHeap([5, 1, 3, 2, 4])
        self.assertEqual(h.peek(), 5)
        self.assertEqual([h.pop() for _ in range(5)], [5, 4, 3, 2, 1])

    def test_priority_queue(self) -> None:
        pq: PriorityQueue[str] = PriorityQueue()
        pq.push("low", priority=10)
        pq.push("first-high", priority=1)
        pq.push("second-high", priority=1)
        self.assertEqual(pq.pop(), "first-high")
        self.assertEqual(pq.pop(), "second-high")
        self.assertEqual(pq.pop(), "low")
