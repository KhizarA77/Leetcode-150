class Solution:
    def canJump(self, nums: List[int]) -> bool:

        n = len(nums) - 1
        if n == 0:
            return True
        last = n
        curr = n-1 
        while curr >= 0:
            if nums[curr] + curr >= last:
                last = curr
            curr -= 1
        if last == 0:
            return True
        return False