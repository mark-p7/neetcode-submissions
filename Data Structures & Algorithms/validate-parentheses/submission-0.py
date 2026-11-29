class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        m = { "(": ")", "{": "}", "[": "]", ")": "(", "}": "{", "]": "[" }
        f = set(["(", "{", "["])
        for c in s:
            if c in f:
                stack.append(c)
            else:
                if len(stack) > 0 and stack[len(stack) - 1] == m[c]:
                    stack.pop()
                else:
                    return False

        return len(stack) == 0
