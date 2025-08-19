class Solution:
    def romanToInt(self, s: str) -> int:
        
        n = len(s)
        map = {
            "I":1,
            "V":5,
            "X":10,
            "L":50,
            "C":100,
            "D":500,
            "M":1000,
            "IV":4,
            "IX":9,
            "XL":40,
            "XC":90,
            "CD":400,
            "CM":900
        }
        
        num = 0 # 1000,
        i = 0
        while i < n:
            letter = s[i]
            if letter == 'I' and i + 1 < n and ((letter + s[i+1]) in map):
                num += map[letter + s[i+1]]
                i += 2
                continue
            if letter == 'X' and i + 1 < n and ((letter + s[i+1]) in map):
                num += map[letter + s[i+1]]
                i += 2
                continue
            if letter == 'C' and i + 1 < n and ((letter + s[i+1]) in map):
                num += map[letter + s[i+1]]
                i += 2
                continue
            
            num += map[letter]
            i += 1
        return num