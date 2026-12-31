import unittest

from pykit import collections as pc
from pykit import formatting as fmt
from pykit import functional as pf
from pykit import validation as val


class TestExtraMisc(unittest.TestCase):
    def test_extra_misc(self) -> None:
        self.assertEqual(pc.transpose_rows([[1, 2], [3, 4]]), [(1, 3), (2, 4)])
        self.assertEqual(pc.frequency_map(["a", "b", "a"]), {"a": 2, "b": 1})
        self.assertEqual(pc.pick({"a": 1, "b": 2}, ["a"]), {"a": 1})
        self.assertEqual(pc.omit({"a": 1, "b": 2}, ["a"]), {"b": 2})

        calls = 0

        @pf.once
        def init() -> int:
            nonlocal calls
            calls += 1
            return 99

        self.assertEqual(init(), 99)
        self.assertEqual(init(), 99)
        self.assertEqual(calls, 1)

        self.assertTrue(val.is_hex_color("#a1b2c3"))
        self.assertTrue(val.is_uuid("550e8400-e29b-41d4-a716-446655440000"))
        self.assertEqual(fmt.format_csv([["a", "b"], [1, 2]]), "a,b\n1,2")
        self.assertEqual(fmt.format_percent(0.456, 1), "45.6%")
