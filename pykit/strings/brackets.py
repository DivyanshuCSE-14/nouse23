"""Balanced delimiter checker."""

from __future__ import annotations

_PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced_brackets(text: str) -> bool:
    stack: list[str] = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in _PAIRS:
            if not stack or stack.pop() != _PAIRS[ch]:
                return False
    return not stack
