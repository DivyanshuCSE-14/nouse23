"""Exact age calculation in full years."""

from __future__ import annotations

from datetime import date


def calculate_age(birth_date: date, as_of: date | None = None) -> int:
    ref = as_of if as_of is not None else date.today()
    years = ref.year - birth_date.year
    if (ref.month, ref.day) < (birth_date.month, birth_date.day):
        years -= 1
    return years
