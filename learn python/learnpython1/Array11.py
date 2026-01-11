from ArrayStack import ArrayStack

# def is_balanced(raw):
#     s = ArrayStack()
#     for i in raw:
#         if i == "{" or i == "[" or i == "(":
#             s.push(i)
#         if i == "}" or i == "]" or i == ")":
#             if s.is_empty():
#                 return False
#             elif s.top() == "{" and i == "}" or s.top() == "[" and i == "]" or s.top() == "(" and i == ")":
#                 s.pop()
#     return s.is_empty()

def is_balanced(expression):
    stack = ArrayStack()
    open_brackets = "({["
    close_brackets = ")}]"
    bracket = {")": "(", "}": "{", "]": "["}

    for char in expression:
        if char in open_brackets:
            stack.push(char)  # เก็บวงเล็บเปิด
        elif char in close_brackets:
            if stack.is_empty() or stack.pop() != bracket[char]:
                return False  # ถ้าไม่มีคู่ที่ตรงกัน แสดงว่าไม่สมดุล

    return stack.is_empty()  # ถ้า stack ว่าง แสดงว่าสมดุล

print(is_balanced)


print("\nTesting Balanced Parentheses:")
expressions = [
    "(a + b) * (c + d)",
    "({[a + b]} - c)",
    "((a + b)",
    "(a + b))",
    "{[()]}",
    "{0]"
]
for expr in expressions:
    print(f"Expression: {expr} --> Balnced: {is_balanced(expr)}")