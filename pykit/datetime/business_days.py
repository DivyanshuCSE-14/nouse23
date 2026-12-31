"""Weekday business day counter."""

from __future__ import annotations

from datetime import date, timedelta


def count_business_days(start: date, end: date) -> int:
    if end < start:
        return -count_business_days(end, start)
    days = 0
    curr = start
    while curr <= end:
        if curr.weekday() < 5:
            days += 1
        curr += timedelta(days=1)
    return days
