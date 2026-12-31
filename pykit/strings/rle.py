"""Run-length encoding and decoding."""

from __future__ import annotations

import re


def rle_encode(text: str) -> str:
    if not text:
        return ""
    parts: list[str] = []
    curr = text[0]
    count = 1
    for ch in text[1:]:
        if ch == curr:
            count += 1
        else:
            parts.append(f"{count}{curr}")
            curr = ch
            count = 1
    parts.append(f"{count}{curr}")
    return "".join(parts)


def rle_decode(encoded: str) -> str:
    return "".join(ch * int(n) for n, ch in re.findall(r"(\d+)(.)", encoded))
