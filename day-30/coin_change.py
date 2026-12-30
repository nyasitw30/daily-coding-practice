"""Day 30: 零钱兑换 (Coin Change)."""


def coin_change(coins, amount):
    """Return the fewest coins needed to make `amount`, or -1 if impossible.

    Classic unbounded-knapsack DP: dp[x] is the fewest coins for amount x.
    Each coin can be reused any number of times.
    """
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x:
                dp[x] = min(dp[x], dp[x - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3      # 5 + 5 + 1
    assert coin_change([2], 3) == -1            # cannot make 3 from 2s
    assert coin_change([1], 0) == 0             # no coins needed
    assert coin_change([1, 3, 4], 6) == 2       # 3 + 3 beats greedy 4 + 1 + 1
    assert coin_change([186, 419, 83, 408], 6249) == 20
    print("All tests passed.")
