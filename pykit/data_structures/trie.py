"""Trie (prefix tree) implementation."""

from __future__ import annotations


class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end = False


class Trie:
    """Prefix tree supporting insert, exact search, prefix lookup, and autocomplete."""

    def __init__(self) -> None:
        self._root = _TrieNode()

    def insert(self, word: str) -> None:
        node = self._root
        for ch in word:
            node = node.children.setdefault(ch, _TrieNode())
        node.is_end = True

    def _find_node(self, prefix: str) -> _TrieNode | None:
        node = self._root
        for ch in prefix:
            node = node.children.get(ch)  # type: ignore[assignment]
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None

    def autocomplete(self, prefix: str) -> list[str]:
        node = self._find_node(prefix)
        if node is None:
            return []
        results: list[str] = []

        def dfs(curr: _TrieNode, path: list[str]) -> None:
            if curr.is_end:
                results.append(prefix + "".join(path))
            for ch in sorted(curr.children):
                path.append(ch)
                dfs(curr.children[ch], path)
                path.pop()

        dfs(node, [])
        return results
