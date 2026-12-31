"""Human-readable byte size formatting."""

from __future__ import annotations


def format_bytes(num_bytes: int | float, binary: bool = True) -> str:
    if num_bytes < 0:
        raise ValueError("num_bytes must be non-negative")
    step = 1024.0 if binary else 1000.0
    units = ["B", "KiB", "MiB", "GiB", "TiB", "PiB"] if binary else ["B", "KB", "MB", "GB", "TB", "PB"]
    value = float(num_bytes)
    for unit in units[:-1]:
        if value < step:
            return f"{value:.2f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= step
    return f"{value:.2f} {units[-1]}"
