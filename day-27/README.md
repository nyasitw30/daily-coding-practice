# Day 27: 反转单链表 (Reverse a Singly Linked List)

把一个单链表原地反转，返回新的头节点；空链表返回 `None`。

## 做法

- 用 `previous` 记录已经反转好的前一段，`node` 指向当前节点。
- 每一步先保存 `node.next`，再把 `node.next` 改为指向 `previous`，然后两个指针一起向前移动。
- 遍历结束后，`previous` 就是反转后链表的头节点。
- 时间复杂度 O(n)，额外空间复杂度 O(1)。

## 运行

```bash
python3 day-27/reverse_linked_list.py
```
