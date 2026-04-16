from pythonds.basic import Stack

def is_matching_parentheses_with_pythonds(s):
    stack = Stack()
    for char in s:
        if char == "(":
            # 遇到左括号，将其压入栈中
            stack.push(char)
        elif char == ")":
            # 遇到右括号
            if stack.isEmpty():
                # 如果栈为空，说明没有对应的左括号，括号不匹配
                return False
            # 弹出栈顶元素
            stack.pop()
    # 遍历结束后，如果栈为空，说明所有括号都匹配
    return stack.isEmpty()

# 测试样例
print(is_matching_parentheses_with_pythonds("((()))"))
print(is_matching_parentheses_with_pythonds("(()"))