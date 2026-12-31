import unittest

from pykit import color, units


class TestColorAndUnits(unittest.TestCase):
    def test_color(self) -> None:
        self.assertEqual(color.hex_to_rgb("#fff"), (255, 255, 255))
        self.assertEqual(color.rgb_to_hex((0, 128, 255)), "#0080ff")
        self.assertAlmostEqual(color.contrast_ratio((0, 0, 0), (255, 255, 255)), 21.0, places=1)
        self.assertEqual(color.blend_rgb((0, 0, 0), (200, 100, 50), 0.5), (100, 50, 25))
        self.assertEqual(color.rgb_to_hsl((255, 0, 0))[0], 0.0)

    def test_units(self) -> None:
        self.assertAlmostEqual(units.c_to_f(100), 212.0)
        self.assertAlmostEqual(units.f_to_c(32), 0.0)
        self.assertAlmostEqual(units.c_to_k(0), 273.15)
        self.assertAlmostEqual(units.miles_to_km(units.km_to_miles(10)), 10.0)
        self.assertAlmostEqual(units.lb_to_kg(units.kg_to_lb(5)), 5.0)
        self.assertAlmostEqual(units.ms_to_kmh(units.kmh_to_ms(72)), 72.0)
