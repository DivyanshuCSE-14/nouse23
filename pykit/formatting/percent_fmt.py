"""Percentage formatting helper."""

from __future__ import annotations


def format_percent(ratio: float, decimals: int = 1) -> str:
    return f"{ratio * 100:.{decimals}f}%"
