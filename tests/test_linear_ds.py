import unittest

from pykit.data_structures import Deque, Queue, Stack


class TestLinearDS(unittest.TestCase):
    def test_stack(self) -> None:
        s: Stack[int] = Stack([1, 2])
        s.push(3)
        self.assertEqual(s.peek(), 3)
        self.assertEqual(list(s), [3, 2, 1])
        self.assertEqual(s.pop(), 3)
        self.assertEqual(len(s), 2)
        s.clear()
        self.assertTrue(s.is_empty())

    def test_queue(self) -> None:
        q: Queue[str] = Queue(["a"])
        q.enqueue("b")
        self.assertEqual(q.peek(), "a")
        self.assertEqual(q.dequeue(), "a")
        self.assertEqual(q.dequeue(), "b")
        self.assertTrue(q.is_empty())

    def test_deque(self) -> None:
        d: Deque[int] = Deque()
        d.push_back(2)
        d.push_front(1)
        d.push_back(3)
        self.assertEqual(d.pop_front(), 1)
        self.assertEqual(d.pop_back(), 3)
        self.assertEqual(d.peek_front(), 2)
