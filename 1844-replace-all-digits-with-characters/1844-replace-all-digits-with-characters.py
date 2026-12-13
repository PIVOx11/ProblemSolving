class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = ""

        for c in s:
            if c.isdigit():
                ans += chr((ord(ans[-1]) + int(c)))
            else:
                ans += c
        
        return ans