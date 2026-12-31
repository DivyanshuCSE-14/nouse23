"""Nested dictionary helpers."""

from __future__ import annotations

from typing import Any, Mapping


def deep_get(data: Mapping[str, Any], path: str, default: Any = None, sep: str = ".") -> Any:
    curr: Any = data
    for part in path.split(sep):
        if isinstance(curr, Mapping) and part in curr:
            curr = curr[part]
        else:
            return default
    return curr


def deep_merge(base: Mapping[str, Any], override: Mapping[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = dict(base)
    for key, value in override.items():
        if key in merged and isinstance(merged[key], Mapping) and isinstance(value, Mapping):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged
