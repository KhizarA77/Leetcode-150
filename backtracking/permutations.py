class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []

        def backtrack(curr):
            if len(curr) == len(nums):
                res.append(list(curr))
                return
            for num in nums:
                if num not in curr:
                    curr.append(num)
                    backtrack(curr)
                    curr.pop()

        # for num in nums:
        backtrack([])
        return res