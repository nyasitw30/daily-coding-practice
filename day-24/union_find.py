"""Day 24: 并查集 (Union-Find / Disjoint Set Union)."""


class UnionFind:
    """Track disjoint sets with path compression and union by size."""

    def __init__(self, elements):
        self.parent = {x: x for x in elements}
        self.size = {x: 1 for x in elements}
        self.components = len(self.parent)

    def find(self, x):
        """Return the representative of x, compressing the path."""
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Merge the sets containing a and b; return True if merged."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True

    def connected(self, a, b):
        """Return True when a and b are in the same set."""
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    uf = UnionFind(["A", "B", "C", "D", "E"])
    assert uf.components == 5
    assert uf.union("A", "B") is True
    assert uf.union("B", "C") is True
    assert uf.union("A", "C") is False  # already connected
    assert uf.connected("A", "C") is True
    assert uf.connected("A", "D") is False
    assert uf.union("D", "E") is True
    assert uf.components == 2
    assert uf.union("C", "E") is True
    assert uf.components == 1
    assert all(uf.connected("A", x) for x in "BCDE")
    print("All tests passed.")
    print(f"components={uf.components}")
