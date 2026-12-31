"""Quarter and ISO week helpers."""

from __future__ import annotations

from datetime import date


def quarter_of(d: date) -> int:
    return (d.month - 1) // 3 + 1


def is_weekend(d: date) -> bool:
    return d.weekday() >= 5
