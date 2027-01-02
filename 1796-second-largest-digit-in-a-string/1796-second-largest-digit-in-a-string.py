class Solution:
    def secondHighest(self, s: str) -> int:
        first=float('-inf')
        second=float('-inf')
        for i in s:
            
            if i.isdigit():
                i=int(i)
                if i>first:
                    second=first
                    first=i

                elif i!=first and i>second:
                    second=i
        return second if second!=float('-inf') else -1
        