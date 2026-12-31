"""O(n) two-sum index lookup."""

from __future__ import annotations

from typing import Sequence


def two_sum(nums: Sequence[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for idx, num in enumerate(nums):
        comp = target - num
        if comp in seen:
            return (seen[comp], idx)
        seen[num] = idx
    return None
