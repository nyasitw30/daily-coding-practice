"""Day 25: LRU 缓存 (Least Recently Used Cache)."""

from collections import OrderedDict


class LRUCache:
    """Fixed-capacity cache evicting the least recently used entry."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._data = OrderedDict()  # oldest (LRU) first, newest last

    def get(self, key, default=None):
        """Return value for key (marking it most recently used), else default."""
        if key not in self._data:
            return default
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key, value):
        """Insert/update key; evict the LRU entry when over capacity."""
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)

    def __len__(self):
        return len(self._data)

    def __contains__(self, key):
        return key in self._data  # does not affect recency


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1  # a becomes most recently used, b is now LRU
    cache.put("c", 3)  # evicts b
    assert "b" not in cache
    assert cache.get("b") is None
    assert cache.get("c") == 3
    cache.put("a", 10)  # update in place, no eviction
    assert len(cache) == 2
    assert cache.get("a") == 10
    cache.put("d", 4)  # c was least recently used after a's update/get
    assert "c" not in cache
    assert cache.get("d") == 4
    print("All tests passed.")
    print(f"size={len(cache)}")
