import unittest

from pykit.data_structures import HashTable, LRUCache


class TestHashAndLRU(unittest.TestCase):
    def test_hash_table(self) -> None:
        ht: HashTable[str, int] = HashTable(initial_capacity=2)
        for i in range(20):
            ht.set(f"k{i}", i)
        self.assertEqual(len(ht), 20)
        self.assertEqual(ht.get("k5"), 5)
        self.assertIn("k19", ht)
        self.assertTrue(ht.delete("k5"))
        self.assertIsNone(ht.get("k5"))

    def test_lru_cache(self) -> None:
        cache: LRUCache[str, int] = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        cache.put("c", 3)
        self.assertNotIn("b", cache)
        self.assertEqual(cache.get("c"), 3)
