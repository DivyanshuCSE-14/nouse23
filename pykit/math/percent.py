"""Percentage calculations."""

from __future__ import annotations


def percent_of(part: float, total: float) -> float:
    if total == 0:
        raise ZeroDivisionError("total cannot be zero")
    return (part / total) * 100.0


def percent_change(old: float, new: float) -> float:
    if old == 0:
        raise ZeroDivisionError("old value cannot be zero")
    return ((new - old) / old) * 100.0
