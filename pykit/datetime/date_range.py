"""Inclusive date range generator."""

from __future__ import annotations

from datetime import date, timedelta


def date_range(start: date, end: date, step_days: int = 1) -> list[date]:
    if step_days <= 0:
        raise ValueError("step_days must be positive")
    out: list[date] = []
    curr = start
    while curr <= end:
        out.append(curr)
        curr += timedelta(days=step_days)
    return out
