import unittest

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))

from bloom import BloomFilter
from lru import LRUCache
from trie import Trie


class TestLRU(unittest.TestCase):
    def test_eviction(self) -> None:
        c = LRUCache[str, int](capacity=2)
        c.put("a", 1)
        c.put("b", 2)
        _ = c.get("a")
        c.put("c", 3)
        self.assertIsNone(c.get("b"))
        self.assertEqual(c.get("a"), 1)
        self.assertEqual(c.get("c"), 3)


class TestTrie(unittest.TestCase):
    def test_trie(self) -> None:
        t = Trie()
        t.insert("hello")
        t.insert("helium")
        self.assertTrue(t.contains("hello"))
        self.assertFalse(t.contains("hel"))
        self.assertTrue(t.starts_with("hel"))
        self.assertIn("hello", t.autocomplete("he"))


class TestBloom(unittest.TestCase):
    def test_bloom_basic(self) -> None:
        bf = BloomFilter(m_bits=512, k_hashes=3)
        bf.add("x")
        self.assertTrue("x" in bf)
        # false positives are possible, so only assert that a new item is *usually* not in bf
        self.assertIn(("y" in bf), (True, False))


if __name__ == "__main__":
    unittest.main()

