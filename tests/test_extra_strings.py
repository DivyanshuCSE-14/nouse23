import unittest

from pykit import strings as ps


class TestExtraStrings(unittest.TestCase):
    def test_extra_strings(self) -> None:
        self.assertEqual(ps.hamming_distance("karolin", "kathrin"), 3)
        self.assertAlmostEqual(ps.jaccard_similarity("a b c", "b c d"), 0.5)
        self.assertEqual(ps.soundex("Robert"), "R163")
        self.assertEqual(ps.rot13(ps.rot13("pykit")), "pykit")
        self.assertTrue(ps.is_balanced_brackets("({[]})"))
        self.assertFalse(ps.is_balanced_brackets("([)]"))
        self.assertTrue(ps.is_pangram("The quick brown fox jumps over the lazy dog"))
        self.assertTrue(ps.is_isogram("subdermatoglyphic"))
        self.assertIn("  line", ps.indent_text("line", "  "))
