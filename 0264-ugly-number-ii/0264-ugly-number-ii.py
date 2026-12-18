class Solution:
    def nthUglyNumber(self, n: int) -> int:
        dp=[0]*(n)
        dp[0]=1
        point2=point3=point5=0
        for i in range(1,n):
            two=dp[point2]*2
            three=dp[point3]*3
            five=dp[point5]*5
            mini=min(two,three,five)
            if mini==two:
                point2+=1
            if mini==three:
                point3+=1
            if mini==five:
                point5+=1
            dp[i]=mini
        return dp[-1]
        
        