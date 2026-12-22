class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count=Counter(s)
        count=sorted(count.values())
        ans=0
        while len(count)>k:
            ans+=count.pop(0)
        return ans
        

        