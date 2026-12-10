class Solution:
    def largestRectangleArea(self, nums: list[int]) -> int:
        stack=[]
        n=len(nums)
        left=[-1]*(n)
        right=[n]*(n)
        for i in range(n):
            while stack and nums[stack[-1]]>=nums[i]:
                stack.pop()
            left[i]=stack[-1] if stack else -1
            stack.append(i)
        stack.clear()
        print(left)
        
        for i in range(len(nums)-1,-1,-1):
            while stack and nums[stack[-1]]>=nums[i]:
                stack.pop()
            right[i]=stack[-1] if stack else n
            stack.append(i)
        print(right)
        maxi=0
        for i in range(n):
            width=right[i]-left[i]-1
            maxi=max(maxi,nums[i]*width)
        return maxi