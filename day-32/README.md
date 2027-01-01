# Day 32: 最长递增子序列 (Longest Increasing Subsequence)

给定一个数字列表，求最长严格递增子序列的长度（保持原顺序，不要求连续）。

## 做法

- 维护数组 `tails`，`tails[k]` 表示长度为 `k + 1` 的递增子序列能取到的最小结尾值。
- `tails` 本身始终有序，对每个数字用二分查找（`bisect_left`）找它该替换的位置；能接在末尾就延长一格。
- 时间复杂度 O(n log n)，空间复杂度 O(n)。

## 运行

```bash
python3 day-32/longest_increasing_subsequence.py
```
