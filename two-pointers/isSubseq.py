class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n = len(t)
        m = len(s)

        i, j = 0, 0
        if m == 0:
            return True
        if n < m:
            return False
        while i < n:
            if t[i] == s[j]:
                j += 1
            i += 1
            if j == m:
                return True
            elif j > m:
                return False
        
        return False