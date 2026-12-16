
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []

    for char in s:
        if char in "([{":
            stack.append(char)

        else:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0


for s in ["()", "()[]{}", "(]", "([)]", "{[]}"]:
    print(is_valid(s))
