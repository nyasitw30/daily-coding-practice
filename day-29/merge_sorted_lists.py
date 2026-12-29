"""Day 29: 合并两个有序链表 (Merge Two Sorted Lists)."""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_sorted_lists(a, b):
    """Merge two ascending singly linked lists into one ascending list."""
    dummy = ListNode()
    tail = dummy
    while a is not None and b is not None:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


def build(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head):
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    assert to_list(merge_two_sorted_lists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_two_sorted_lists(None, None)) == []
    assert to_list(merge_two_sorted_lists(build([]), build([0]))) == [0]
    assert to_list(merge_two_sorted_lists(build([-5, 0, 9]), build([-3, 2]))) == [-5, -3, 0, 2, 9]
    assert to_list(merge_two_sorted_lists(build([1, 1, 1]), build([1, 1]))) == [1, 1, 1, 1, 1]
    print("All tests passed.")
