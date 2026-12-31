"""Collection utilities."""

from .chunk import chunk
from .flatten import flatten
from .group_by import group_by
from .mapping import deep_get, deep_merge
from .partition import partition
from .unique import unique
from .window import sliding_window

__all__ = [
    "chunk",
    "deep_get",
    "deep_merge",
    "flatten",
    "group_by",
    "partition",
    "sliding_window",
    "unique",
]
