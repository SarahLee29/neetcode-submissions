class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        p = 0
        s = set()
        l = len(nums)
        nums.sort()
        '''while p  < l - 2:
            for i in range(p + 1, l):
                for j in range(i + 1, l):
                    if nums[p] + nums[i] + nums[j] == 0:
                        s.add((nums[p], nums[i], nums[j]))
           
            while (p < l - 3) and (nums[p] == nums[p + 1]):
                p += 1
            p += 1
        '''
        
        while p < l - 2:
            p1 = p + 1
            p2 = l - 1
            comp = -nums[p]
            while p1 < l - 1 and p2 > p1:
                if nums[p1] + nums[p2] == comp:
                    s.add((nums[p], nums[p1], nums[p2]))
                    p1 += 1
                elif nums[p1] + nums[p2] > comp:
                    p2 -= 1
                else:
                    p1 += 1
            p += 1
        res = list(s)
        return res

        
            

