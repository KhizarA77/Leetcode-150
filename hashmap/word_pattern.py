class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:

        mapping = {}
        reverse_mapping = {}

        s = s.split(' ')

        if len(pattern) != len(s):
            return False
        
        ptr = 0
        n = len(s)

        while ptr < n:
            if pattern[ptr] not in mapping and s[ptr] not in reverse_mapping:
                mapping[pattern[ptr]] = s[ptr]
                reverse_mapping[s[ptr]] = pattern[ptr]
            elif pattern[ptr] in mapping and s[ptr] in reverse_mapping:
                if mapping[pattern[ptr]] != s[ptr] or reverse_mapping[s[ptr]] != pattern[ptr]:
                    return False
            else:
                return False
            ptr += 1
        return True