import unittest

from pykit import collections as pc
from pykit import functional as pf


class TestCollectionsAndFunctional(unittest.TestCase):
    def test_collections(self) -> None:
        self.assertEqual(pc.chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])
        self.assertEqual(pc.flatten([1, [2, [3, 4]]]), [1, 2, 3, 4])
        self.assertEqual(pc.unique([1, 2, 1, 3, 2]), [1, 2, 3])
        self.assertEqual(pc.group_by([1, 2, 3, 4], lambda x: x % 2), {1: [1, 3], 0: [2, 4]})
        self.assertEqual(pc.partition([1, 2, 3, 4], lambda x: x > 2), ([3, 4], [1, 2]))
        self.assertEqual(pc.sliding_window([1, 2, 3, 4], 3), [[1, 2, 3], [2, 3, 4]])
        self.assertEqual(pc.deep_get({"a": {"b": 42}}, "a.b"), 42)
        self.assertEqual(pc.deep_merge({"a": {"x": 1}}, {"a": {"y": 2}}), {"a": {"x": 1, "y": 2}})

    def test_functional(self) -> None:
        fn = pf.compose(lambda x: x * 2, lambda x: x + 3)
        self.assertEqual(fn(4), 14)
        self.assertEqual(pf.pipe(4, lambda x: x + 3, lambda x: x * 2), 14)

        calls = 0

        @pf.memoize
        def square(n: int) -> int:
            nonlocal calls
            calls += 1
            return n * n

        self.assertEqual(square(5), 25)
        self.assertEqual(square(5), 25)
        self.assertEqual(calls, 1)

        tries = 0

        @pf.retry(attempts=3)
        def flaky() -> str:
            nonlocal tries
            tries += 1
            if tries < 3:
                raise RuntimeError("boom")
            return "ok"

        self.assertEqual(flaky(), "ok")
