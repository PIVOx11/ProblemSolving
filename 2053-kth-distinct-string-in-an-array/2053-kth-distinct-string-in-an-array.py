class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counter = Counter(arr)
        ans = []
        for s in arr:
            if counter[s] > 1:
                continue
            ans.append(s)
        
        return ans[k-1] if k-1 < len(ans) else ""