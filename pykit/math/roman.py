"""Roman numeral conversion (1..3999)."""

from __future__ import annotations

_TABLE = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]
_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def int_to_roman(num: int) -> str:
    if not (1 <= num <= 3999):
        raise ValueError("num must be between 1 and 3999")
    parts: list[str] = []
    for val, sym in _TABLE:
        count, num = divmod(num, val)
        parts.append(sym * count)
    return "".join(parts)


def roman_to_int(text: str) -> int:
    s = text.upper()
    total = 0
    prev = 0
    for ch in reversed(s):
        val = _VALUES[ch]
        total += -val if val < prev else val
        prev = val
    return total
