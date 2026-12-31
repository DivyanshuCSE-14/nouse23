import unittest

from pykit.data_structures import BinarySearchTree, DisjointSet, Trie


class TestTreesAndDSU(unittest.TestCase):
    def test_bst(self) -> None:
        bst: BinarySearchTree[int] = BinarySearchTree()
        for value in [5, 3, 7, 2, 4, 6, 8]:
            bst.insert(value)
        self.assertEqual(bst.inorder(), [2, 3, 4, 5, 6, 7, 8])
        self.assertEqual(bst.min_value(), 2)
        self.assertEqual(bst.max_value(), 8)
        self.assertTrue(bst.delete(5))
        self.assertNotIn(5, bst)
        self.assertEqual(bst.inorder(), [2, 3, 4, 6, 7, 8])

    def test_trie(self) -> None:
        trie = Trie()
        for word in ["apple", "app", "apricot", "banana"]:
            trie.insert(word)
        self.assertTrue(trie.search("app"))
        self.assertFalse(trie.search("ap"))
        self.assertTrue(trie.starts_with("apr"))
        self.assertEqual(trie.autocomplete("ap"), ["app", "apple", "apricot"])

    def test_disjoint_set(self) -> None:
        dsu = DisjointSet([1, 2, 3, 4])
        self.assertTrue(dsu.union(1, 2))
        self.assertFalse(dsu.union(1, 2))
        self.assertTrue(dsu.connected(1, 2))
        self.assertFalse(dsu.connected(1, 3))
