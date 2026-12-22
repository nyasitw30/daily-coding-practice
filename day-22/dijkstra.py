"""Day 22: Dijkstra 最短路径 (Dijkstra's Shortest Path)."""

import heapq
import math


def dijkstra(graph, start):
    """Return shortest distances from start; unreachable nodes are inf."""
    dist = {node: math.inf for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for nxt, w in graph.get(node, []):
            nd = d + w
            if nd < dist.get(nxt, math.inf):
                dist[nxt] = nd
                heapq.heappush(heap, (nd, nxt))
    return dist


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
        "E": [],
    }
    result = dijkstra(graph, "A")
    assert result == {"A": 0, "B": 3, "C": 1, "D": 4, "E": math.inf}
    assert dijkstra({"X": []}, "X") == {"X": 0}
    print("All tests passed.")
    print(result)
