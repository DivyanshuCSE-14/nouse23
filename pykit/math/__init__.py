"""Math, geometry, and number theory utilities."""

from . import geometry
from .angles import deg_to_rad, rad_to_deg
from .base_convert import from_base, to_base
from .bitwise import count_set_bits, is_power_of_two
from .combinatorics import factorial, ncr, npr
from .factors import divisors, prime_factors
from .fractions_util import simplify_fraction
from .gcd_lcm import extended_gcd, gcd, lcm
from .interpolation import clamp, lerp
from .matrix import matmul, transpose
from .modular import mod_inv, mod_pow
from .percent import percent_change, percent_of
from .polynomial import eval_polynomial
from .primes import is_prime, next_prime
from .roman import int_to_roman, roman_to_int
from .roots import is_perfect_square, sqrt_newton
from .sequences import collatz_sequence, triangular_numbers
from .sieve import sieve_of_eratosthenes
from .statistics import mean, median, std_dev, variance
from .vectors import cosine_similarity, dot, norm

__all__ = [
    "clamp",
    "collatz_sequence",
    "cosine_similarity",
    "count_set_bits",
    "deg_to_rad",
    "divisors",
    "dot",
    "eval_polynomial",
    "extended_gcd",
    "factorial",
    "from_base",
    "gcd",
    "geometry",
    "int_to_roman",
    "is_perfect_square",
    "is_power_of_two",
    "is_prime",
    "lcm",
    "lerp",
    "matmul",
    "mean",
    "median",
    "mod_inv",
    "mod_pow",
    "ncr",
    "next_prime",
    "norm",
    "npr",
    "percent_change",
    "percent_of",
    "prime_factors",
    "rad_to_deg",
    "roman_to_int",
    "sieve_of_eratosthenes",
    "simplify_fraction",
    "sqrt_newton",
    "std_dev",
    "to_base",
    "transpose",
    "triangular_numbers",
    "variance",
]
