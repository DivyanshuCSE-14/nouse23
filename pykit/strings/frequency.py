"""Character and word frequency counters."""

from __future__ import annotations

import re
from collections import Counter


def word_frequency(text: str) -> dict[str, int]:
    words = re.findall(r"[a-zA-Z0-9']+", text.lower())
    return dict(Counter(words))


def char_frequency(text: str, ignore_whitespace: bool = False) -> dict[str, int]:
    chars = (ch for ch in text if not (ignore_whitespace and ch.isspace()))
    return dict(Counter(chars))
