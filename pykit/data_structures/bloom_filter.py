"""Simple Bloom filter using SHA-256 and MD5 salted hashes."""

from __future__ import annotations

import hashlib


class BloomFilter:
    """Space-efficient probabilistic set membership filter."""

    def __init__(self, size: int = 1024, hash_count: int = 4) -> None:
        if size <= 0 or hash_count <= 0:
            raise ValueError("size and hash_count must be positive")
        self._size = size
        self._hash_count = hash_count
        self._bits = bytearray((size + 7) // 8)

    def _positions(self, item: str) -> list[int]:
        raw = item.encode("utf-8")
        positions: list[int] = []
        for seed in range(self._hash_count):
            digest = hashlib.sha256(f"{seed}:".encode("ascii") + raw).digest()
            val = int.from_bytes(digest[:8], "big")
            positions.append(val % self._size)
        return positions

    def add(self, item: str) -> None:
        for pos in self._positions(item):
            self._bits[pos // 8] |= 1 << (pos % 8)

    def __contains__(self, item: object) -> bool:
        if not isinstance(item, str):
            return False
        return all((self._bits[pos // 8] & (1 << (pos % 8))) != 0 for pos in self._positions(item))
