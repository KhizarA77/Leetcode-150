class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        
        n = len(triangle)
        dp = [[float('inf')] * n for _ in range(n)]
        # return dp
        for j in range(0, len(dp[n-1])):
            dp[n-1][j] = 0

        for i in range(n-2, -1, -1):
            for j in range(len(triangle[i])):
                dp[i][j] = min(dp[i+1][j] + triangle[i+1][j], dp[i+1][j+1] + triangle[i+1][j+1])
        return dp[0][0] + triangle[0][0]
        

    
            