# Day 30: 零钱兑换 (Coin Change)

给定不同面额的硬币（每种数量无限）和一个总金额，求凑出该金额所需的最少硬币数；凑不出返回 -1。

## 做法

- 动态规划：`dp[x]` 表示凑出金额 `x` 的最少硬币数，`dp[0] = 0`。
- 对每个金额 `x`，尝试最后一枚硬币取每种面额：`dp[x] = min(dp[x], dp[x - coin] + 1)`。
- 用 `amount + 1` 作为不可达哨兵值，最后仍为哨兵则返回 -1。
- 时间复杂度 O(amount × len(coins))，空间复杂度 O(amount)。

## 运行

```bash
python3 day-30/coin_change.py
```
