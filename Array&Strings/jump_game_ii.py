class Solution:
    def jump(self, nums: List[int]) -> int:
        # Essentially need to find the lowest index which allows jumping from that to last. 
        n = len(nums)

        dp = [float('inf')] * n
        dp[0] = 0
        # dp[i] min num of ways to get to i

        for i in range(n):
            jumps = dp[i]
            for x in range(i+1, min(nums[i] + i + 1, n)):
                dp[x] = min(1+jumps, dp[x])

        return dp[n-1]