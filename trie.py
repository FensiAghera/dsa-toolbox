from __future__ import annotations


class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.is_end = False


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def contains(self, word: str) -> bool:
        node = self.root
        for ch in word:
            node = node.children.get(ch)
            if node is None:
                return False
        return node.is_end

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return False
        return True

    def autocomplete(self, prefix: str, limit: int = 10) -> list[str]:
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return []

        out: list[str] = []

        def dfs(n: TrieNode, path: list[str]) -> None:
            if len(out) >= limit:
                return
            if n.is_end:
                out.append(prefix + "".join(path))
            for ch in sorted(n.children.keys()):
                path.append(ch)
                dfs(n.children[ch], path)
                path.pop()

        dfs(node, [])
        return out

