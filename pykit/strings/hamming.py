"""Hamming distance for equal-length strings."""

from __future__ import annotations


def hamming_distance(a: str, b: str) -> int:
    if len(a) != len(b):
        raise ValueError("strings must have equal length")
    return sum(ch_a != ch_b for ch_a, ch_b in zip(a, b))
