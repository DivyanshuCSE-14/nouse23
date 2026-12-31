import math
import unittest

from pykit.math import geometry as geo


class TestGeometry(unittest.TestCase):
    def test_geometry(self) -> None:
        self.assertEqual(geo.euclidean_distance((0, 0), (3, 4)), 5.0)
        self.assertEqual(geo.manhattan_distance((0, 0), (3, 4)), 7.0)
        self.assertEqual(geo.midpoint((0, 0), (4, 6)), (2.0, 3.0))
        self.assertAlmostEqual(geo.triangle_area_heron(3, 4, 5), 6.0)
        self.assertAlmostEqual(geo.circle_area(1), math.pi)
        self.assertEqual(geo.rectangle_area(3, 4), 12)
        self.assertEqual(geo.polygon_area([(0, 0), (4, 0), (4, 3), (0, 3)]), 12.0)
        self.assertTrue(geo.segments_intersect((0, 0), (2, 2), (0, 2), (2, 0)))
