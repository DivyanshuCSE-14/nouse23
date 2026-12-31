"""Mask sensitive strings while preserving trailing characters."""

from __future__ import annotations


def mask_string(text: str, visible_end: int = 4, mask_char: str = "*") -> str:
    if visible_end <= 0:
        return mask_char * len(text)
    if len(text) <= visible_end:
        return text
    return mask_char * (len(text) - visible_end) + text[-visible_end:]
