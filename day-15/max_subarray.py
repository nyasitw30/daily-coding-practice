"""Day 15: maximum subarray sum (最大子数组和，Kadane 算法).

给定整数列表，找出和最大的连续子数组，返回这个最大和。
一遍扫描维护“以当前位置结尾的最大和”：要么接上前面的子数组，
要么从当前位置重新开始，取较大者；再用它更新全局最大值。
空列表没有子数组，返回 None。
"""


def max_subarray_sum(numbers):
    """Return the largest sum of any contiguous subarray, else None if empty."""
    if not numbers:
        return None
    best_ending_here = numbers[0]
    best_so_far = numbers[0]
    for value in numbers[1:]:
        best_ending_here = max(value, best_ending_here + value)
        best_so_far = max(best_so_far, best_ending_here)
    return best_so_far


if __name__ == "__main__":
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_sum([1]) == 1
    assert max_subarray_sum([5, 4, -1, 7, 8]) == 23
    assert max_subarray_sum([-1, -2, -3]) == -1
    assert max_subarray_sum([0, 0, 0]) == 0
    assert max_subarray_sum([-5, 0, -2]) == 0
    assert max_subarray_sum([2, -1, 2]) == 3
    assert max_subarray_sum([]) is None
    print("All tests passed.")
    print(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
