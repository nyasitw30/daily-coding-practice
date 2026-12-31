"""Day 31: 编辑距离 (Edit Distance)."""


def edit_distance(word1, word2):
    """Return the minimum edits to turn `word1` into `word2`.

    One edit is an insert, delete, or replace of a single character.
    Classic two-string DP with a rolling row: dp[j] is the distance
    between the processed prefix of word1 and word2[:j].
    """
    dp = list(range(len(word2) + 1))
    for i, c1 in enumerate(word1, start=1):
        prev = dp[0]
        dp[0] = i
        for j, c2 in enumerate(word2, start=1):
            cur = dp[j]
            if c1 == c2:
                dp[j] = prev
            else:
                dp[j] = 1 + min(prev, dp[j], dp[j - 1])
            prev = cur
    return dp[len(word2)]


if __name__ == "__main__":
    assert edit_distance("horse", "ros") == 3       # replace, delete, delete
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "abc") == 3            # insert all
    assert edit_distance("abc", "") == 3            # delete all
    assert edit_distance("same", "same") == 0
    assert edit_distance("kitten", "sitting") == 3
    print("All tests passed.")
