"""Collection utilities."""

from .chunk import chunk
from .flatten import flatten
from .frequency import frequency_map
from .group_by import group_by
from .mapping import deep_get, deep_merge
from .partition import partition
from .select import omit, pick
from .transpose import transpose_rows
from .unique import unique
from .window import sliding_window

__all__ = [
    "chunk",
    "deep_get",
    "deep_merge",
    "flatten",
    "frequency_map",
    "group_by",
    "omit",
    "partition",
    "pick",
    "sliding_window",
    "transpose_rows",
    "unique",
]
