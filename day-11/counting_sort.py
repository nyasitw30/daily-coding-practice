"""Day 11: counting sort (计数排序).

把一列整数按升序排列：先数出每个值出现了几次，
再按值的大小顺序把每个值重复写出相应的次数。
用最小值做偏移，所以负数也能排；返回一个新列表。
"""


def counting_sort(values):
    """Return a new list with the integers in values sorted ascending."""
    if not values:
        return []
    lo = min(values)
    hi = max(values)
    counts = [0] * (hi - lo + 1)
    for value in values:
        counts[value - lo] += 1
    result = []
    for offset, count in enumerate(counts):
        result.extend([lo + offset] * count)
    return result


if __name__ == "__main__":
    assert counting_sort([]) == []
    assert counting_sort([1]) == [1]
    assert counting_sort([1, 2, 3]) == [1, 2, 3]
    assert counting_sort([3, 2, 1]) == [1, 2, 3]
    assert counting_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert counting_sort([4, 4, 1, 4, 2]) == [1, 2, 4, 4, 4]
    assert counting_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert counting_sort([9, 7, 5, 3, 1, 2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert counting_sort([2, 2, 2]) == [2, 2, 2]
    assert counting_sort([0, 0, 5, 0, 3]) == [0, 0, 0, 3, 5]
    original = [5, 2, 9, 1, 7]
    assert counting_sort(original) == [1, 2, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7]
    print("All tests passed.")
    print(counting_sort([5, 2, 9, 1, 7]))
