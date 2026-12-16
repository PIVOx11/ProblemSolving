class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            if stack and ord(stack[-1]) - ord(c) in (1, -1, 25, -25):
                stack.pop()
                continue
            stack.append(c)
        
        return "".join(stack)