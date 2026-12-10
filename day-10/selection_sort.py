"""Day 10: selection sort (选择排序).

把一列数字按升序排列：每一轮从还没排好的部分里
找出最小的元素，把它换到这部分的开头，
前面排好的部分始终保持有序，直到全部排好。
"""


def selection_sort(values):
    """Return a new list with the numbers in values sorted ascending."""
    result = list(values)
    for i in range(len(result)):
        min_index = i
        for j in range(i + 1, len(result)):
            if result[j] < result[min_index]:
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result


if __name__ == "__main__":
    assert selection_sort([]) == []
    assert selection_sort([1]) == [1]
    assert selection_sort([1, 2, 3]) == [1, 2, 3]
    assert selection_sort([3, 2, 1]) == [1, 2, 3]
    assert selection_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert selection_sort([4, 4, 1, 4, 2]) == [1, 2, 4, 4, 4]
    assert selection_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert selection_sort([9, 7, 5, 3, 1, 2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert selection_sort([2, 2, 2]) == [2, 2, 2]
    original = [5, 2, 9, 1, 7]
    assert selection_sort(original) == [1, 2, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7]
    print("All tests passed.")
    print(selection_sort([5, 2, 9, 1, 7]))
