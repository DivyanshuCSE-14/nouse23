"""American Soundex phonetic encoding."""

from __future__ import annotations

_MAP = {
    "B": "1", "F": "1", "P": "1", "V": "1",
    "C": "2", "G": "2", "J": "2", "K": "2", "Q": "2", "S": "2", "X": "2", "Z": "2",
    "D": "3", "T": "3",
    "L": "4",
    "M": "5", "N": "5",
    "R": "6",
}


def soundex(word: str) -> str:
    letters = [ch.upper() for ch in word if ch.isalpha()]
    if not letters:
        return ""
    first = letters[0]
    digits: list[str] = []
    prev = _MAP.get(first, "")
    for ch in letters[1:]:
        code = _MAP.get(ch, "")
        if code and code != prev:
            digits.append(code)
        prev = code
    return (first + "".join(digits) + "000")[:4]
