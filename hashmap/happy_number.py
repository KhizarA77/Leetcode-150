class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        def square_of_numbers(num):
            res = 0
            num = str(num)
            for c in num:
                res += int(c) * int(c)

            return res

        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            n = square_of_numbers(n)

        return True
            