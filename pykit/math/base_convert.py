"""Convert non-negative integers between arbitrary bases (2..36)."""

from __future__ import annotations

_DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def to_base(number: int, base: int) -> str:
    if not (2 <= base <= 36):
        raise ValueError("base must be between 2 and 36")
    if number == 0:
        return "0"
    neg = number < 0
    n = abs(number)
    chars: list[str] = []
    while n > 0:
        n, rem = divmod(n, base)
        chars.append(_DIGITS[rem])
    if neg:
        chars.append("-")
    return "".join(reversed(chars))


def from_base(text: str, base: int) -> int:
    if not (2 <= base <= 36):
        raise ValueError("base must be between 2 and 36")
    return int(text, base)
