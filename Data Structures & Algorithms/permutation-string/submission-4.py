class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool: 
        if len(s1) > len(s2):
            return False

        s1_map = {}
        for char in s1:
            if char not in s1_map.keys():
                s1_map[char] = 1
            else:
                s1_map[char] += 1
        
        left = 0
        right = 0
        matched = 0
        
        while right < len(s2): 
            if s2[right] not in s1_map:
                for i in range(left, right):
                    s1_map[s2[i]] += 1
                right += 1
                left = right
                matched = 0
                continue

            while s1_map[s2[right]] == 0:   
                s1_map[s2[left]] += 1           
                left += 1
                matched -= 1              
                    
            
            matched += 1
            s1_map[s2[right]] -= 1
            right += 1  
            
            if matched == len(s1):
                return True  

        return False