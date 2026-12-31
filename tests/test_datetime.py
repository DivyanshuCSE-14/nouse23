import unittest
from datetime import date

from pykit import datetime as pdt


class TestDatetime(unittest.TestCase):
    def test_datetime_helpers(self) -> None:
        self.assertTrue(pdt.is_leap_year(2024))
        self.assertEqual(pdt.days_in_month(2024, 2), 29)
        self.assertEqual(pdt.count_business_days(date(2026, 12, 28), date(2027, 1, 1)), 5)
        self.assertEqual(len(pdt.date_range(date(2026, 1, 1), date(2026, 1, 5))), 5)
        self.assertEqual(pdt.calculate_age(date(2000, 6, 15), date(2026, 6, 14)), 25)
        self.assertEqual(pdt.format_relative_seconds(-120), "2 minutes ago")
        self.assertEqual(pdt.quarter_of(date(2026, 12, 31)), 4)
        self.assertFalse(pdt.is_weekend(date(2026, 12, 31)))
