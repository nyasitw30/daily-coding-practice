"""Day 28: detect a cycle in a singly linked list (Floyd's tortoise and hare)."""


class ListNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def has_cycle(head):
    """Return True if the list loops back on itself, else False.

    Two pointers move at different speeds: slow one step, fast two steps.
    If there is a cycle, fast eventually laps slow and they meet; if the
    list ends, fast reaches None. O(n) time, O(1) extra space.
    """
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def build(values, cycle_to=None):
    """Build a list from values; if cycle_to is set, link the tail back
    to the node at that index."""
    nodes = [ListNode(v) for v in values]
    for current, nxt in zip(nodes, nodes[1:]):
        current.next = nxt
    if nodes and cycle_to is not None:
        nodes[-1].next = nodes[cycle_to]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    assert has_cycle(None) is False
    assert has_cycle(build([1])) is False
    assert has_cycle(build([1, 2, 3, 4])) is False
    assert has_cycle(build([1], cycle_to=0)) is True
    assert has_cycle(build([3, 2, 0, -4], cycle_to=1)) is True
    assert has_cycle(build([1, 2], cycle_to=0)) is True
    print("All tests passed.")
