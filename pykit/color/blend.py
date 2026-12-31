"""Linear RGB blending."""

from __future__ import annotations

from .convert import RGB


def blend_rgb(a: RGB, b: RGB, t: float = 0.5) -> RGB:
    return (
        int(round(a[0] + (b[0] - a[0]) * t)),
        int(round(a[1] + (b[1] - a[1]) * t)),
        int(round(a[2] + (b[2] - a[2]) * t)),
    )
