"""Day 5: binary search (二分查找).

在一个已排序的列表里查找目标值，返回它的下标；找不到返回 -1。
每次把查找范围对半缩小，所以比逐个比较快得多。
"""


def binary_search(values, target):
    """Return the index of target in sorted list values, or -1 if absent."""
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


if __name__ == "__main__":
    assert binary_search([], 3) == -1
    assert binary_search([1], 1) == 0
    assert binary_search([1], 2) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([1, 3, 5, 7, 9], 0) == -1
    assert binary_search([1, 3, 5, 7, 9], 10) == -1
    assert binary_search([2, 4, 6, 8, 10, 12], 8) == 3
    print("All tests passed.")
    print(binary_search([1, 3, 5, 7, 9], 7))
