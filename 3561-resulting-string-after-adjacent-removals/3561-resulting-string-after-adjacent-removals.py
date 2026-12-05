class Solution:
    def resultingString(self, s: str) -> str:
        res=[]
        for i in s:
            if not res:
                res.append(i)
            
            elif res:
                diff=abs(ord(i)-ord(res[-1]))%26 
                if diff==1 or diff==25:
                    res.pop()
                else:
                    res.append(i)
            # print(res,i)
        return "".join(res)
        