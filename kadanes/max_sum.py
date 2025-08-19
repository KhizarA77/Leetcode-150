class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = -(10 ** 4) - 1
        curr_sum = 0
        for num in nums:
            curr_sum = curr_sum + num
            if curr_sum > max_sum:
                max_sum = curr_sum
            # Reset if curr_sum becomes less than zero
            if curr_sum < 0:
                curr_sum = 0
        return max_sum