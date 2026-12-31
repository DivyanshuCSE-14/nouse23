"""Identifier case conversion helpers."""

from __future__ import annotations

import re


def _split_words(text: str) -> list[str]:
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    return [w.lower() for w in re.split(r"[^a-zA-Z0-9]+", spaced) if w]


def to_snake_case(text: str) -> str:
    return "_".join(_split_words(text))


def to_kebab_case(text: str) -> str:
    return "-".join(_split_words(text))


def to_camel_case(text: str) -> str:
    words = _split_words(text)
    if not words:
        return ""
    return words[0] + "".join(w.capitalize() for w in words[1:])


def to_pascal_case(text: str) -> str:
    return "".join(w.capitalize() for w in _split_words(text))
