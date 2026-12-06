"""Day 6: merge sort (归并排序).

把一列数字按升序排列：先把列表对半拆开，分别排好序，
再把两个有序的部分合并成一个有序列表。
"""


def merge_sort(values):
    """Return a new list with the numbers in values sorted ascending."""
    if len(values) <= 1:
        return list(values)
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return _merge(left, right)


def _merge(left, right):
    """Merge two sorted lists into one sorted list."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([3, 2, 1]) == [1, 2, 3]
    assert merge_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert merge_sort([4, 4, 1, 4, 2]) == [1, 2, 4, 4, 4]
    assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert merge_sort([9, 7, 5, 3, 1, 2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    original = [5, 2, 9, 1, 7]
    assert merge_sort(original) == [1, 2, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7]
    print("All tests passed.")
    print(merge_sort([5, 2, 9, 1, 7]))
