class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        total=0
        count=0
        banned=set(banned)
        for i in range(1,n+1):
            if i in banned:
                continue
            total+=i
            if total>maxSum:
                break
            count+=1
        return count

        