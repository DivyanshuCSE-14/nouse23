import unittest

from pykit.data_structures import DoublyLinkedList, SinglyLinkedList


class TestLinkedLists(unittest.TestCase):
    def test_singly_linked_list(self) -> None:
        ll = SinglyLinkedList([1, 2, 3])
        ll.prepend(0)
        self.assertEqual(ll.to_list(), [0, 1, 2, 3])
        self.assertTrue(ll.remove(2))
        self.assertFalse(ll.find(2))
        ll.reverse()
        self.assertEqual(ll.to_list(), [3, 1, 0])
        self.assertEqual(ll.pop_front(), 3)

    def test_doubly_linked_list(self) -> None:
        dl = DoublyLinkedList([10, 20])
        dl.prepend(5)
        dl.append(30)
        self.assertEqual(list(dl.reversed_iter()), [30, 20, 10, 5])
        self.assertEqual(dl.pop_front(), 5)
        self.assertEqual(dl.pop_back(), 30)
        self.assertEqual(len(dl), 2)
