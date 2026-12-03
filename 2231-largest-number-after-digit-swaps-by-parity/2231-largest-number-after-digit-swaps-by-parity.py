class Solution:
    def largestInteger(self, num: int) -> int:
        new=str(num)
        odd=[]
        even=[]
        for i in new:
            if int(i)%2:
                odd.append(int(i))
            else:
                even.append(int(i))
        res=0
        odd.sort()
        even.sort()

        for i in new:
            res=res*10
            if int(i)%2==0:
                res+=even.pop()
            else:
                res+=odd.pop()
        return res


        