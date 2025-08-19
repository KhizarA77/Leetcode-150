class Solution:
    def climbStairs(self, n: int) -> int:

        dp = {}
        
        def dfs(i):
            if i == 0 or i == 1:
                return 1
            if i in dp:
                return dp[i]
        
            
            val = dfs(i-1) + dfs(i-2)
            dp[i] = val
            return val
        return dfs(n)