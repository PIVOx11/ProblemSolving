import math

class Solution:
    def bulbSwitch(self, n: int) -> int:
        # bulbs = [False] * n

        # for i in range(1, n+1):
        #     for idx, bulb in enumerate(bulbs, start=1):
        #         if idx % i == 0:
        #             bulbs[idx - 1] = not bulbs[idx - 1]
        #     # print("round:", i, bulbs)

        # # print("Final", bulbs)
        # return bulbs.count(True)
        """Brute force."""

        return int(math.sqrt(n))