"""Day 13: valid parentheses (栈：有效括号判断).

用栈判断一串括号是否有效：左括号入栈，遇到右括号时，
栈顶必须是与之配对的左括号，否则无效；扫完后栈为空才有效。
只处理 ()、[]、{} 三种括号，其他字符直接判为无效。
"""


def is_valid_parentheses(text):
    """Return True if the bracket string text is correctly matched."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
        else:
            return False
    return not stack


if __name__ == "__main__":
    assert is_valid_parentheses("") == True
    assert is_valid_parentheses("()") == True
    assert is_valid_parentheses("()[]{}") == True
    assert is_valid_parentheses("({[]})") == True
    assert is_valid_parentheses("((()))") == True
    assert is_valid_parentheses("(") == False
    assert is_valid_parentheses(")") == False
    assert is_valid_parentheses("(]") == False
    assert is_valid_parentheses("([)]") == False
    assert is_valid_parentheses("(()") == False
    assert is_valid_parentheses("())") == False
    assert is_valid_parentheses("(a)") == False
    print("All tests passed.")
    print(is_valid_parentheses("({[]})"))
