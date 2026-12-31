import unittest

from pykit import strings as ps


class TestStrings(unittest.TestCase):
    def test_string_helpers(self) -> None:
        self.assertEqual(ps.to_snake_case("HelloWorldFoo"), "hello_world_foo")
        self.assertEqual(ps.to_kebab_case("HelloWorld"), "hello-world")
        self.assertEqual(ps.to_camel_case("hello_world"), "helloWorld")
        self.assertEqual(ps.to_pascal_case("hello_world"), "HelloWorld")
        self.assertEqual(ps.slugify("Hello, World! 2026"), "hello-world-2026")
        self.assertTrue(ps.is_palindrome("A man, a plan, a canal: Panama"))
        self.assertTrue(ps.is_anagram("Dormitory", "Dirty room"))
        self.assertEqual(ps.levenshtein_distance("kitten", "sitting"), 3)
        self.assertEqual(ps.truncate("abcdef", 5), "ab...")
        self.assertEqual(ps.collapse_whitespace("  a   b\tc  "), "a b c")
        self.assertEqual(ps.render_template("Hi {{ name }}!", {"name": "pykit"}), "Hi pykit!")
        self.assertEqual(ps.caesar_shift("abcXYZ", 2), "cdeZAB")
        self.assertEqual(ps.rle_decode(ps.rle_encode("aaabbc")), "aaabbc")
        self.assertEqual(ps.kmp_search("ababcababa", "aba"), [0, 5, 7])
        self.assertEqual(ps.mask_string("1234567890", 4), "******7890")
