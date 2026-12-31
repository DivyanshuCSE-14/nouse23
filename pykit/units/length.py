"""Length conversion helpers."""

from __future__ import annotations


def km_to_miles(km: float) -> float:
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    return miles / 0.621371


def m_to_feet(meters: float) -> float:
    return meters * 3.28084
