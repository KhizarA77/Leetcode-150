class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        mapping = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        res = []
        if not digits:
            return []
        def backtrack(i, curr):
            if i == len(digits):
                res.append(str(curr))
                return
            for c in mapping[digits[i]]:
                copy = curr[:]
                copy += c
                backtrack(i+1, copy)

        backtrack(0, '')
        return res