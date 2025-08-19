class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if not s:
            return 0
        
        seen = set()
        l, r = 0, 1
        
        seen.add(s[0])
        n = len(s)
        max_length = 1
        while r < n:
            if s[r] in seen:
                seen.remove(s[l])
                l += 1
                
            else:
                seen.add(s[r])
                r += 1
                max_length = max(max_length, r - l)
        return max_length