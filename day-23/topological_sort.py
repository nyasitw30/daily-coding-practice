"""Day 23: 拓扑排序 (Topological Sort, Kahn's algorithm)."""

from collections import deque


def topological_sort(graph):
    """Return a topological order of a DAG; raise ValueError on a cycle."""
    indegree = {node: 0 for node in graph}
    for node, neighbours in graph.items():
        for nxt in neighbours:
            indegree[nxt] = indegree.get(nxt, 0) + 1

    queue = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order


if __name__ == "__main__":
    graph = {
        "A": ["C"],
        "B": ["C", "D"],
        "C": ["E"],
        "D": ["E"],
        "E": [],
    }
    result = topological_sort(graph)
    assert result == ["A", "B", "C", "D", "E"]
    assert topological_sort({"X": []}) == ["X"]
    try:
        topological_sort({"A": ["B"], "B": ["A"]})
    except ValueError:
        pass
    else:
        raise AssertionError("cycle should raise ValueError")
    print("All tests passed.")
    print(result)
