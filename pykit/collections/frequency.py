"""Count occurrences of items in an iterable."""

from __future__ import annotations

from collections import Counter
from typing import Hashable, Iterable, TypeVar

T = TypeVar("T", bound=Hashable)


def frequency_map(items: Iterable[T]) -> dict[T, int]:
    return dict(Counter(items))
