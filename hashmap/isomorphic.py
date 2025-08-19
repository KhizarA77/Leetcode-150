class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        n = len(s)

        ptr = 0
        mapping = {}
        reverse_mapping = {}
        
        while ptr < n:
            if s[ptr] not in mapping and t[ptr] not in reverse_mapping:
                mapping[s[ptr]] = t[ptr]
                reverse_mapping[t[ptr]] = s[ptr]
            elif s[ptr] in mapping and t[ptr] in reverse_mapping:
                if mapping[s[ptr]] != t[ptr] or reverse_mapping[t[ptr]] != s[ptr]:
                    return False
            else:
                return False
            ptr += 1

        return True