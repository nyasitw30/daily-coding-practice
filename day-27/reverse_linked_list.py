"""Day 27: Reverse a singly linked list."""


class ListNode:
    """One node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def build_list(values):
    """Build a linked list from values, preserving their order."""
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    """Convert a linked list back to a Python list."""
    values = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def reverse_list(head):
    """Reverse a singly linked list in place and return the new head."""
    previous = None
    node = head
    while node is not None:
        next_node = node.next
        node.next = previous
        previous = node
        node = next_node
    return previous


if __name__ == "__main__":
    assert to_list(reverse_list(build_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse_list(build_list([1]))) == [1]
    assert to_list(reverse_list(build_list([]))) == []
    assert to_list(reverse_list(build_list(["a", "b", "c"]))) == ["c", "b", "a"]
    print("All tests passed.")
