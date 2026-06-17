class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        p1 = 1
       
        for i in range(1,len(nums)):        
            if nums[i] > nums[i-1]:       
                nums[p1] = nums[i]
                p1 += 1
                continue
        return p1



        