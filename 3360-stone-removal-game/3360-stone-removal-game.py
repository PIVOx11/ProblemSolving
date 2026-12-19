class Solution:
    def canAliceWin(self, n: int) -> bool:
        ans = 0
        counter = 10

        while counter <= n:
            n -= counter
            counter -= 1
        return False if counter % 2 == 0 else True