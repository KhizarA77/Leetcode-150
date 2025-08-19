class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        # return dfs[n-1][m-1]
        m = len(grid)
        n = len(grid[0])
        
        dp = [[float('inf')] * n for _ in range(m)]

        dp[0][0] = 0

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                if i == 0:
                    dp[i][j] = dp[i][j-1] + grid[i][j-1]
                    continue
                if j == 0:
                    dp[i][j] = dp[i-1][j] + grid[i-1][j]
                    continue
                dp[i][j] = min(dp[i-1][j] + grid[i-1][j], dp[i][j-1] + grid[i][j-1])

        return dp[m-1][n-1] + grid[m-1][n-1]

                