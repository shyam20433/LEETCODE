import heapq
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count=Counter(s)
        # count=sorted(count.values())
        mini=list(count.values())
        print(mini)
        heapq.heapify(mini)
        ans=0
        while len(mini)>k:
            ans+=heapq.heappop(mini)
        return ans
        

        
        