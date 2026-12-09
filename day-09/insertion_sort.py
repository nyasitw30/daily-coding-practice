"""Day 9: insertion sort (插入排序).

把一列数字按升序排列：从左往右依次取每个元素，
把它插进前面已经排好的部分里正确的位置，
前面排好的部分始终保持有序，直到全部排好。
"""


def insertion_sort(values):
    """Return a new list with the numbers in values sorted ascending."""
    result = list(values)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


if __name__ == "__main__":
    assert insertion_sort([]) == []
    assert insertion_sort([1]) == [1]
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert insertion_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert insertion_sort([4, 4, 1, 4, 2]) == [1, 2, 4, 4, 4]
    assert insertion_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert insertion_sort([9, 7, 5, 3, 1, 2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert insertion_sort([2, 2, 2]) == [2, 2, 2]
    original = [5, 2, 9, 1, 7]
    assert insertion_sort(original) == [1, 2, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7]
    print("All tests passed.")
    print(insertion_sort([5, 2, 9, 1, 7]))
