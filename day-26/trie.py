"""Day 26: Trie (prefix tree)."""


class Trie:
    """Store words and answer exact-word and prefix queries."""

    def __init__(self):
        self.children = {}
        self.is_end = False

    def insert(self, word):
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
        node.is_end = True

    def _find(self, prefix):
        node = self
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._find(prefix) is not None


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "banana"]:
        trie.insert(word)
    assert trie.search("apple") is True
    assert trie.search("app") is True
    assert trie.search("appl") is False
    assert trie.search("banana") is True
    assert trie.starts_with("appl") is True
    assert trie.starts_with("ban") is True
    assert trie.starts_with("cat") is False
    print("All tests passed.")
