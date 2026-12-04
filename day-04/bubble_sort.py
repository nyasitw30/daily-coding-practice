"""Day 4: bubble sort (冒泡排序).

用冒泡排序把一列数字按升序排列。
"""

def bubble_sort(values):
    """Return a new list with the values sorted in ascending order."""
    result = list(values)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([3, 1, 2]) == [1, 2, 3]
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    print("All tests passed.")
    print(bubble_sort([5, 2, 9, 1, 7]))
