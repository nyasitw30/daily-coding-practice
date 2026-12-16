"""Day 16: merge intervals (合并区间).

给定一组区间 [start, end]，把所有重叠或首尾相接的区间合并，
返回合并后的区间列表，按起点升序排列。
先按起点排序，再一遍扫描：当前区间与已合并的最后一个区间
重叠（起点 <= 上一个终点）就把终点延长到两者较大者，
否则把它作为新区间追加。空列表返回空列表。
"""


def merge_intervals(intervals):
    """Return the intervals with all overlapping ones merged."""
    if not intervals:
        return []
    ordered = sorted([list(interval) for interval in intervals])
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([[1, 4], [2, 3]]) == [[1, 4]]
    assert merge_intervals([[5, 7]]) == [[5, 7]]
    assert merge_intervals([]) == []
    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]
    assert merge_intervals([[1, 4], [0, 4]]) == [[0, 4]]
    assert merge_intervals([[1, 4], [5, 6]]) == [[1, 4], [5, 6]]
    print("All tests passed.")
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
