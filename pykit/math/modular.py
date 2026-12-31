"""Modular exponentiation and inverse."""

from __future__ import annotations


def mod_pow(base: int, exp: int, mod: int) -> int:
    if mod <= 0:
        raise ValueError("mod must be positive")
    return pow(base, exp, mod)


def mod_inv(a: int, mod: int) -> int:
    """Return the modular multiplicative inverse of a modulo mod."""
    if mod <= 0:
        raise ValueError("mod must be positive")
    return pow(a, -1, mod)
