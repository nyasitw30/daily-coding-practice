# Day 28: 检测单链表环 (Linked List Cycle)

判断一个单链表是否有环；空链表和无环链表返回 `False`。

## 做法

- 快慢指针（Floyd 判圈）：`slow` 每次走一步，`fast` 每次走两步。
- 有环时快指针最终会追上慢指针，两者相遇；无环时快指针先到达 `None`。
- 时间复杂度 O(n)，额外空间复杂度 O(1)。

## 运行

```bash
python3 day-28/linked_list_cycle.py
```
