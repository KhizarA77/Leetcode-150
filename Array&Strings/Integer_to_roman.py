class Solution:
    def intToRoman(self, num: int) -> str:

        def isPowerOfTen(val):
            return val == 10 or val == 100 or val == 1000 or val == 1
        
        values = [(1000,'M'), (900, 'CM'), (500,'D'), (400, 'CD'), (100,'C'), (90, 'XC'), (50,'L'), (40, 'XL'), (10,'X'), (9, 'IX'), (5,'V'), (4, 'IV'), (1,'I')]
        index = 0
        n = len(values)
        res = ''
        while num != 0 and index < n:
            val = values[index][0]
            temp = num - val
            if temp >= 0:
                num = temp
                res += values[index][1]
                if not isPowerOfTen(val):
                    index += 1
            else:
                index += 1

        return res
        
        