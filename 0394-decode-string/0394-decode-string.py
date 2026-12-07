class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        string=""
        num=0
        for i in s:
            if i.isdigit():
                num=num*10+int(i)
            elif i=="[":
                stack.append([string,num])
                num=0
                string=""
            elif i=="]":
                prev_string,prev_num=stack.pop()
                string=prev_string+string*prev_num
            else:
                string+=i
        return string        