"""Format rows as a CSV string."""

from __future__ import annotations

import csv
import io
from typing import Sequence


def format_csv(rows: Sequence[Sequence[object]]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerows(rows)
    return buf.getvalue().rstrip("\n")
