"""Human-readable relative time labels."""

from __future__ import annotations


def format_relative_seconds(delta_seconds: float) -> str:
    future = delta_seconds > 0
    sec = abs(int(round(delta_seconds)))
    if sec < 5:
        return "just now"
    for unit, size in (("day", 86400), ("hour", 3600), ("minute", 60), ("second", 1)):
        if sec >= size:
            count = sec // size
            label = f"{count} {unit}" + ("s" if count != 1 else "")
            return f"in {label}" if future else f"{label} ago"
    return "just now"
