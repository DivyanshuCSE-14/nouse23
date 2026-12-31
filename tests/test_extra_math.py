import unittest

from pykit import math as pm


class TestExtraMath(unittest.TestCase):
    def test_extra_math(self) -> None:
        self.assertEqual(pm.int_to_roman(1994), "MCMXCIV")
        self.assertEqual(pm.roman_to_int("MCMXCIV"), 1994)
        self.assertEqual(pm.simplify_fraction(6, -9), (-2, 3))
        self.assertTrue(pm.is_perfect_square(49))
        self.assertAlmostEqual(pm.sqrt_newton(2), 2 ** 0.5, places=6)
        self.assertAlmostEqual(pm.rad_to_deg(pm.deg_to_rad(180)), 180.0)
        self.assertEqual(pm.percent_of(25, 200), 12.5)
        self.assertEqual(pm.eval_polynomial([2, 3, 1], 2), 15.0)
        self.assertTrue(pm.is_power_of_two(64))
        self.assertEqual(pm.count_set_bits(13), 3)
