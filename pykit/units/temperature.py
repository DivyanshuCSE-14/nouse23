"""Temperature conversion helpers."""

from __future__ import annotations


def c_to_f(celsius: float) -> float:
    return celsius * 9.0 / 5.0 + 32.0


def f_to_c(fahrenheit: float) -> float:
    return (fahrenheit - 32.0) * 5.0 / 9.0


def c_to_k(celsius: float) -> float:
    return celsius + 273.15
