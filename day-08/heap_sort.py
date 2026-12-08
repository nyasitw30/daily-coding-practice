"""Day 8: heap sort (堆排序).

把一列数字按升序排列：先把列表建成一个最大堆
（父节点总是不小于子节点），再反复把堆顶的最大值
换到列表末尾、把剩下的部分重新建成堆，
从后往前依次固定最大的、次大的……元素。
"""


def _sift_down(values, start, end):
    """Move values[start] down until the heap property holds."""
    root = start
    while True:
        left = 2 * root + 1
        right = left + 1
        largest = root
        if left <= end and values[left] > values[largest]:
            largest = left
        if right <= end and values[right] > values[largest]:
            largest = right
        if largest == root:
            return
        values[root], values[largest] = values[largest], values[root]
        root = largest


def heap_sort(values):
    """Return a new list with the numbers in values sorted ascending."""
    heap = list(values)
    n = len(heap)
    for start in range(n // 2 - 1, -1, -1):
        _sift_down(heap, start, n - 1)
    for end in range(n - 1, 0, -1):
        heap[0], heap[end] = heap[end], heap[0]
        _sift_down(heap, 0, end - 1)
    return heap


if __name__ == "__main__":
    assert heap_sort([]) == []
    assert heap_sort([1]) == [1]
    assert heap_sort([1, 2, 3]) == [1, 2, 3]
    assert heap_sort([3, 2, 1]) == [1, 2, 3]
    assert heap_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert heap_sort([4, 4, 1, 4, 2]) == [1, 2, 4, 4, 4]
    assert heap_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert heap_sort([9, 7, 5, 3, 1, 2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert heap_sort([2, 2, 2]) == [2, 2, 2]
    original = [5, 2, 9, 1, 7]
    assert heap_sort(original) == [1, 2, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7]
    print("All tests passed.")
    print(heap_sort([5, 2, 9, 1, 7]))
