"""Basic descriptive statistics."""

from __future__ import annotations

import math
from typing import Sequence


def mean(values: Sequence[float]) -> float:
    if not values:
        raise ValueError("mean requires at least one value")
    return sum(values) / len(values)


def median(values: Sequence[float]) -> float:
    if not values:
        raise ValueError("median requires at least one value")
    sorted_vals = sorted(values)
    mid = len(sorted_vals) // 2
    if len(sorted_vals) % 2 == 1:
        return float(sorted_vals[mid])
    return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2.0


def variance(values: Sequence[float], sample: bool = False) -> float:
    n = len(values)
    if n == 0 or (sample and n < 2):
        raise ValueError("insufficient data for variance")
    mu = mean(values)
    denom = n - 1 if sample else n
    return sum((x - mu) ** 2 for x in values) / denom


def std_dev(values: Sequence[float], sample: bool = False) -> float:
    return math.sqrt(variance(values, sample=sample))
