class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        left = 0
        right = 1
        seen = {s[left] : left}
        maxl = 1
        while (right < len(s)): 
            if (s[right] in seen.keys()) and (seen[s[right]] >= left):
                left = 1 + seen[s[right]]
            seen.update({s[right]: right})                    
                
            maxl = max(right - left + 1, maxl)
            right += 1   
        return maxl
        