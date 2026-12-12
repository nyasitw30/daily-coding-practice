"""Day 12: radix sort (基数排序).

把一列整数按升序排列：从个位到最高位，逐位做稳定的计数排序。
先把负数和非负数分开，负数按绝对值排好后再倒序取负，
这样每一位上的计数排序只处理非负整数；返回一个新列表。
"""


def _radix_sort_non_negative(values):
    """Sort non-negative integers ascending, one digit at a time."""
    result = list(values)
    if not result:
        return result
    place = 1
    highest = max(result)
    while highest // place > 0:
        counts = [0] * 10
        for value in result:
            counts[(value // place) % 10] += 1
        for digit in range(1, 10):
            counts[digit] += counts[digit - 1]
        ordered = [0] * len(result)
        for value in reversed(result):
            digit = (value // place) % 10
            counts[digit] -= 1
            ordered[counts[digit]] = value
        result = ordered
        place *= 10
    return result


def radix_sort(values):
    """Return a new list with the integers in values sorted ascending."""
    negatives = [-value for value in values if value < 0]
    non_negatives = [value for value in values if value >= 0]
    sorted_negatives = [-value for value in reversed(_radix_sort_non_negative(negatives))]
    return sorted_negatives + _radix_sort_non_negative(non_negatives)


if __name__ == "__main__":
    assert radix_sort([]) == []
    assert radix_sort([1]) == [1]
    assert radix_sort([1, 2, 3]) == [1, 2, 3]
    assert radix_sort([3, 2, 1]) == [1, 2, 3]
    assert radix_sort([170, 45, 75, 90, 802, 24, 2, 66]) == [2, 24, 45, 66, 75, 90, 170, 802]
    assert radix_sort([4, 4, 1, 4, 2]) == [1, 2, 4, 4, 4]
    assert radix_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert radix_sort([-170, 45, -75, 90, -2]) == [-170, -75, -2, 45, 90]
    assert radix_sort([1000, 1, 100, 10]) == [1, 10, 100, 1000]
    assert radix_sort([2, 2, 2]) == [2, 2, 2]
    assert radix_sort([0, 0, 5, 0, 3]) == [0, 0, 0, 3, 5]
    original = [170, 45, 75, 90, 802, 24, 2, 66]
    assert radix_sort(original) == [2, 24, 45, 66, 75, 90, 170, 802]
    assert original == [170, 45, 75, 90, 802, 24, 2, 66]
    print("All tests passed.")
    print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))
