"""Compact number formatting (1.5K, 2.3M, ...)."""

from __future__ import annotations


def format_compact(value: int | float) -> str:
    sign = "-" if value < 0 else ""
    num = abs(float(value))
    for threshold, suffix in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if num >= threshold:
            return f"{sign}{num / threshold:.1f}{suffix}".replace(".0" + suffix, suffix)
    return f"{sign}{int(num)}" if num.is_integer() else f"{sign}{num:.2f}"
