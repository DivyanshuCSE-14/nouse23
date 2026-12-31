"""Ordinal number formatting (1st, 2nd, 3rd, ...)."""

from __future__ import annotations


def format_ordinal(n: int) -> str:
    abs_n = abs(n)
    if 10 <= abs_n % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(abs_n % 10, "th")
    return f"{n}{suffix}"
