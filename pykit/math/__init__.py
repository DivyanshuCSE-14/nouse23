"""Math and number theory utilities."""

from .base_convert import from_base, to_base
from .combinatorics import factorial, ncr, npr
from .factors import divisors, prime_factors
from .gcd_lcm import extended_gcd, gcd, lcm
from .interpolation import clamp, lerp
from .matrix import matmul, transpose
from .modular import mod_inv, mod_pow
from .primes import is_prime, next_prime
from .sequences import collatz_sequence, triangular_numbers
from .sieve import sieve_of_eratosthenes
from .statistics import mean, median, std_dev, variance
from .vectors import cosine_similarity, dot, norm

__all__ = [
    "clamp",
    "collatz_sequence",
    "cosine_similarity",
    "divisors",
    "dot",
    "extended_gcd",
    "factorial",
    "from_base",
    "gcd",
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
    "prime_factors",
    "sieve_of_eratosthenes",
    "std_dev",
    "to_base",
    "transpose",
    "triangular_numbers",
    "variance",
]
