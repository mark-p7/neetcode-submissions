class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        m = { ")": "(", "}": "{", "]": "[" }
        for c in s:
            if c not in m.keys():
                stack.append(c)
            else:
                if len(stack) > 0 and stack[len(stack) - 1] == m[c]:
                    stack.pop()
                else:
                    return False

        return len(stack) == 0
