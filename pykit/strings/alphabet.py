"""Alphabet-based string predicates."""

from __future__ import annotations

import string


def is_pangram(text: str) -> bool:
    return set(string.ascii_lowercase).issubset(text.lower())


def is_isogram(text: str) -> bool:
    letters = [ch.lower() for ch in text if ch.isalpha()]
    return len(letters) == len(set(letters))
