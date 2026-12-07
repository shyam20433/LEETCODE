class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:

        hash=[[num,i] for i,num in enumerate(nums)]
        res=[0]*(len(nums))
        def merge(nums):
            if len(nums)<=1:
                return nums
            mid=len(nums)//2
            left=merge(nums[:mid])
            right=merge(nums[mid:])

            return mergeSort(left,right)
        
        def mergeSort(left,right):
            sortd=[]
            i=0
            j=0
            while i<len(left) and j<len(right):
                if left[i][0]>right[j][0]:
                    res[left[i][1]]+=len(right)-j
                    sortd.append(left[i])
                    i+=1
                else:
                    sortd.append(right[j])
                    j+=1
            while i<len(left):
                sortd.append(left[i])
                i+=1
            while j<len(right):
                sortd.append(right[j])
                j+=1

            return sortd
        merge(hash)
        return res
            
        