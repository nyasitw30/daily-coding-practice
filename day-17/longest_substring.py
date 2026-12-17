"""Day 17: longest substring without repeating characters (最长无重复子串).

给定一个字符串，返回不含重复字符的最长子串的长度。
用滑动窗口：右端逐个字符往右扩，记录每个字符最近出现的位置；
如果新字符在当前窗口里出现过，就把左端跳到它上次位置的下一位，
这样窗口里始终没有重复字符，再用窗口长度更新答案。
空字符串返回 0。
"""


def longest_substring_length(s):
    """Return the length of the longest substring with no repeated character."""
    last_seen = {}
    left = 0
    best = 0
    for right, char in enumerate(s):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert longest_substring_length("abcabcbb") == 3
    assert longest_substring_length("bbbbb") == 1
    assert longest_substring_length("pwwkew") == 3
    assert longest_substring_length("") == 0
    assert longest_substring_length("a") == 1
    assert longest_substring_length("abcdef") == 6
    assert longest_substring_length("abba") == 2
    assert longest_substring_length("dvdf") == 3
    print("All tests passed.")
    print(longest_substring_length("abcabcbb"))
