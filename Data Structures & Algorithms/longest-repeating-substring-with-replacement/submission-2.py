class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxl = 1
        for target in set(s):
            left = 0
            right = 0
            count = k

            while right < len(s):
                if s[right] == target:
                    right += 1
                elif count > 0:
                    count -= 1
                    right += 1
                else:
                    maxl = max(maxl, right - left)
                    if s[left] != target:
                        count += 1
                    left += 1
                    
            maxl = max(maxl, right - left)

        return maxl
          
                
        