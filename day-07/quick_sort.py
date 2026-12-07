"""Day 7: quick sort (快速排序).

把一列数字按升序排列：选第一个元素做基准（pivot），
把其余元素分成比基准小的和比基准大的两组，
两组各自递归排好序，再拼成：小的一组 + 等于基准的 + 大的一组。
"""


def quick_sort(values):
    """Return a new list with the numbers in values sorted ascending."""
    if len(values) <= 1:
        return list(values)
    pivot = values[0]
    smaller = [x for x in values[1:] if x < pivot]
    equal = [x for x in values if x == pivot]
    larger = [x for x in values[1:] if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


if __name__ == "__main__":
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([1, 2, 3]) == [1, 2, 3]
    assert quick_sort([3, 2, 1]) == [1, 2, 3]
    assert quick_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert quick_sort([4, 4, 1, 4, 2]) == [1, 2, 4, 4, 4]
    assert quick_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert quick_sort([9, 7, 5, 3, 1, 2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert quick_sort([2, 2, 2]) == [2, 2, 2]
    original = [5, 2, 9, 1, 7]
    assert quick_sort(original) == [1, 2, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7]
    print("All tests passed.")
    print(quick_sort([5, 2, 9, 1, 7]))
