class Solution:
    def largestRectangleArea(self, nums: list[int]) -> int:
        n=len(nums)
        left=[-1]*(n)
        right=[n]*(n)
        stack=[]
        for i in range(n):
            while stack and nums[stack[-1]]>=nums[i]:
                stack.pop()
            left[i]=stack[-1] if stack else -1
            stack.append(i)
        stack.clear()
        for i in range(n-1,-1,-1):
            while stack and nums[stack[-1]]>=nums[i]:
                stack.pop()
            right[i]=stack[-1] if stack else n
            stack.append(i)
        maxi=0
        for i in range(n):
            width=right[i]-left[i]-1
            maxi=max(maxi,nums[i]*width)
        return maxi
        