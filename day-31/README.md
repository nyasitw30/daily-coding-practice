# Day 31: 编辑距离 (Edit Distance)

把字符串 `word1` 变成 `word2`，每步可插入、删除或替换一个字符，求最少步数。

## 做法

- 动态规划：`dp[i][j]` 表示 `word1[:i]` 变成 `word2[:j]` 的最少步数。
- 字符相同时 `dp[i][j] = dp[i-1][j-1]`；不同时取替换、删除、插入三者最小值加一。
- 只保留一行滚动数组，空间从 O(m×n) 降到 O(n)。
- 时间复杂度 O(m×n)，空间复杂度 O(n)。

## 运行

```bash
python3 day-31/edit_distance.py
```
