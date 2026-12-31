import unittest

from pykit import math as pm


class TestMath(unittest.TestCase):
    def test_number_theory(self) -> None:
        self.assertTrue(pm.is_prime(29))
        self.assertFalse(pm.is_prime(1))
        self.assertEqual(pm.next_prime(10), 11)
        self.assertEqual(pm.sieve_of_eratosthenes(10), [2, 3, 5, 7])
        self.assertEqual(pm.gcd(48, 18), 6)
        self.assertEqual(pm.lcm(4, 6), 12)
        self.assertEqual(pm.extended_gcd(30, 20)[0], 10)
        self.assertEqual(pm.prime_factors(60), [2, 2, 3, 5])
        self.assertEqual(pm.divisors(12), [1, 2, 3, 4, 6, 12])

    def test_stats_and_linalg(self) -> None:
        self.assertEqual(pm.mean([1, 2, 3, 4]), 2.5)
        self.assertEqual(pm.median([1, 3, 2, 4]), 2.5)
        self.assertAlmostEqual(pm.std_dev([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)
        self.assertEqual(pm.dot([1, 2], [3, 4]), 11)
        self.assertEqual(pm.matmul([[1, 2]], [[3], [4]]), [[11]])
        self.assertEqual(pm.to_base(255, 16), "FF")
        self.assertEqual(pm.from_base("FF", 16), 255)
        self.assertEqual(pm.clamp(15, 0, 10), 10)
        self.assertEqual(pm.lerp(0, 10, 0.5), 5.0)
