class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second = -1

        for c in s:
            if not c.isdigit():
                continue

            i = int(c)

            if i > largest:
                largest, second = i, largest
            elif i > second and i != largest:
                second = i
        
        return second