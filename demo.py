from lru import LRUCache
from trie import Trie
from bloom import BloomFilter


def main() -> None:
    print("LRU demo")
    lru = LRUCache[str, int](capacity=2)
    lru.put("a", 1)
    lru.put("b", 2)
    _ = lru.get("a")
    lru.put("c", 3)  # evicts b
    print("  a:", lru.get("a"))
    print("  b:", lru.get("b"))
    print("  c:", lru.get("c"))

    print("\nTrie demo")
    t = Trie()
    for w in ["cat", "car", "cart", "dog", "doll"]:
        t.insert(w)
    print("  contains('car'):", t.contains("car"))
    print("  starts_with('ca'):", t.starts_with("ca"))
    print("  autocomplete('ca'):", t.autocomplete("ca", limit=10))

    print("\nBloom filter demo")
    bf = BloomFilter(m_bits=1024, k_hashes=4)
    for x in ["alice", "bob", "chloe"]:
        bf.add(x)
    print("  'alice' in bf:", "alice" in bf)
    print("  'zach' in bf:", "zach" in bf)


if __name__ == "__main__":
    main()

