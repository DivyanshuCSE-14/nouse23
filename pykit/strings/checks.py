"""Palindrome and anagram checks."""

from __future__ import annotations

from collections import Counter


def is_palindrome(text: str, ignore_case: bool = True, alnum_only: bool = True) -> bool:
    chars = [ch for ch in text if ch.isalnum()] if alnum_only else list(text)
    if ignore_case:
        chars = [ch.lower() for ch in chars]
    return chars == chars[::-1]


def is_anagram(a: str, b: str, ignore_case: bool = True, alnum_only: bool = True) -> bool:
    def clean(s: str) -> list[str]:
        chars = [ch for ch in s if ch.isalnum()] if alnum_only else list(s)
        return [ch.lower() for ch in chars] if ignore_case else chars

    return Counter(clean(a)) == Counter(clean(b))
