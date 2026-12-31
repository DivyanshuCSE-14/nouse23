"""ROT13 text transform."""

from __future__ import annotations

import codecs


def rot13(text: str) -> str:
    return codecs.encode(text, "rot_13")
