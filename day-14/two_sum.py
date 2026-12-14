"""Day 14: two sum (哈希表：两数之和).

给定整数列表和目标值，找出两个不同下标，使对应元素之和等于目标值。
用哈希表记录已见过的数值及其下标：扫到 x 时先查 target - x
是否已出现，出现则直接返回两个下标，一遍扫描即可。
找不到时返回 None。
"""


def two_sum(numbers, target):
    """Return [i, j] (i < j) with numbers[i] + numbers[j] == target, else None."""
    seen = {}
    for index, value in enumerate(numbers):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]
    assert two_sum([1, 2, 3], 7) is None
    assert two_sum([], 0) is None
    assert two_sum([5], 5) is None
    print("All tests passed.")
    print(two_sum([2, 7, 11, 15], 9))
