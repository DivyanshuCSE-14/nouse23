"""Line wrapping and indentation helpers."""

from __future__ import annotations

import textwrap


def wrap_text(text: str, width: int = 80) -> str:
    return textwrap.fill(text, width=width)


def indent_text(text: str, prefix: str = "    ") -> str:
    return textwrap.indent(text, prefix)
