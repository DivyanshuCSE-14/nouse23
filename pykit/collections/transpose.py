"""Transpose iterable rows into columns."""

from __future__ import annotations

from itertools import zip_longest
from typing import Any, Iterable


def transpose_rows(rows: Iterable[Iterable[Any]], fillvalue: Any = None) -> list[tuple[Any, ...]]:
    return list(zip_longest(*rows, fillvalue=fillvalue))
