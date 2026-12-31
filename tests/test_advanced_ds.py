import unittest

from pykit.data_structures import (
    Bag,
    BiDict,
    BloomFilter,
    CircularBuffer,
    FenwickTree,
    LFUCache,
    MultiDict,
    OrderedSet,
    RingSet,
    SegmentTree,
    SparseTable,
)


class TestAdvancedDS(unittest.TestCase):
    def test_buffers_and_sets(self) -> None:
        cb: CircularBuffer[int] = CircularBuffer(2)
        cb.push(1)
        cb.push(2)
        cb.push(3)
        self.assertEqual(list(cb), [2, 3])
        self.assertTrue(cb.is_full())

        bf = BloomFilter()
        bf.add("pykit")
        self.assertIn("pykit", bf)

        oset = OrderedSet([3, 1, 2, 1])
        self.assertEqual(list(oset), [3, 1, 2])

        rs: RingSet[int] = RingSet(2)
        self.assertTrue(rs.add(1))
        self.assertFalse(rs.add(1))
        rs.add(2)
        rs.add(3)
        self.assertNotIn(1, rs)

    def test_range_structures(self) -> None:
        ft = FenwickTree([1, 2, 3, 4, 5])
        self.assertEqual(ft.range_sum(1, 3), 9.0)
        ft.add(2, 7)
        self.assertEqual(ft.range_sum(1, 3), 16.0)

        st = SegmentTree([1, 2, 3, 4, 5])
        self.assertEqual(st.query(1, 3), 9.0)
        st.update(2, 10)
        self.assertEqual(st.query(1, 3), 16.0)

        rmq = SparseTable([5, 2, 8, 1, 9])
        self.assertEqual(rmq.query_min(0, 2), 2)
        self.assertEqual(rmq.query_min(1, 4), 1)

    def test_mappings_and_lfu(self) -> None:
        lfu: LFUCache[str, int] = LFUCache(2)
        lfu.put("a", 1)
        lfu.put("b", 2)
        self.assertEqual(lfu.get("a"), 1)
        lfu.put("c", 3)
        self.assertIsNone(lfu.get("b"))

        bd: BiDict[str, int] = BiDict()
        bd.set("one", 1)
        self.assertEqual(bd.get_key(1), "one")

        md: MultiDict[str, int] = MultiDict()
        md.add("x", 1)
        md.add("x", 2)
        self.assertEqual(md.get_all("x"), [1, 2])

        bag = Bag(["a", "b", "a"])
        self.assertEqual(bag.count("a"), 2)
        bag.remove("a")
        self.assertEqual(bag.count("a"), 1)
