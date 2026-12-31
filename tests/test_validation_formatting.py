import unittest

from pykit import formatting as fmt
from pykit import validation as val


class TestValidationAndFormatting(unittest.TestCase):
    def test_validation(self) -> None:
        self.assertTrue(val.is_email("user@example.com"))
        self.assertFalse(val.is_email("not-an-email"))
        self.assertTrue(val.is_url("https://github.com/DivyanshuCSE-13"))
        self.assertTrue(val.is_ipv4("127.0.0.1"))
        self.assertFalse(val.is_ipv4("999.0.0.1"))
        self.assertTrue(val.is_in_range(5, 1, 10))

    def test_formatting(self) -> None:
        self.assertEqual(fmt.format_bytes(1024), "1.00 KiB")
        self.assertEqual(fmt.format_duration(3661), "1h 1m 1s")
        self.assertEqual(fmt.format_ordinal(21), "21st")
        self.assertEqual(fmt.format_ordinal(12), "12th")
        self.assertEqual(fmt.format_compact(1500), "1.5K")
        table = fmt.format_markdown_table(["A", "B"], [[1, 2]])
        self.assertIn("| A | B |", table)
