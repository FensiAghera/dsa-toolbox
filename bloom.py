from __future__ import annotations

import hashlib


class BloomFilter:
    """
    Simple Bloom filter:
    - bit array stored as an int (compact for small sizes)
    - k hash functions derived from sha256(item + salt_i)
    """

    def __init__(self, m_bits: int = 2048, k_hashes: int = 4) -> None:
        if m_bits <= 0:
            raise ValueError("m_bits must be > 0")
        if k_hashes <= 0:
            raise ValueError("k_hashes must be > 0")
        self.m = m_bits
        self.k = k_hashes
        self.bits = 0

    def _hashes(self, item: str) -> list[int]:
        out: list[int] = []
        b = item.encode("utf-8")
        for i in range(self.k):
            h = hashlib.sha256(b + i.to_bytes(2, "little")).digest()
            idx = int.from_bytes(h[:8], "little") % self.m
            out.append(idx)
        return out

    def add(self, item: str) -> None:
        for idx in self._hashes(item):
            self.bits |= 1 << idx

    def __contains__(self, item: str) -> bool:
        for idx in self._hashes(item):
            if (self.bits >> idx) & 1 == 0:
                return False
        return True

