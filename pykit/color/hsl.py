"""RGB to HSL conversion."""

from __future__ import annotations

import colorsys

from .convert import RGB


def rgb_to_hsl(rgb: RGB) -> tuple[float, float, float]:
    r, g, b = (c / 255.0 for c in rgb)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return (round(h * 360.0, 2), round(s * 100.0, 2), round(l * 100.0, 2))
