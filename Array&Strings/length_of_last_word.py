class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        n = len(s)

        start = n - 1

        while start >= 0:
            # Find first char from end
            if s[start].isalpha():
                break
            start -= 1

        length = 0
        
        while start >= 0 and s[start].isalpha():
            length += 1
            start -= 1

        return length