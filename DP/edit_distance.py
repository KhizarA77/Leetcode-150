class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        n = len(word1)
        m = len(word2)
        
        dp = [[501] * (m+1) for _ in range(n+1)]

        for i in range(n+1):
            dp[i][m] = n - i
        for i in range(m+1):
            dp[n][i] = m - i

        for i in range(n-1, -1, -1):
            for j in range(m-1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i+1][j+1]
                else:
                    dp[i][j] = 1 + min(dp[i+1][j+1], dp[i+1][j], dp[i][j+1])
        return dp[0][0]
        
        # def dfs(i, j):
        #     if i >= n and j >= m:
        #         return 0
        #     if i >= n:
        #         return m - j
        #     if j >= m:
        #         return n - i
        #     if (i, j) in dp:
        #         return dp[(i,j)]
            
        #     if word1[i] == word2[j]:
        #         res = dfs(i+1, j+1)
        #         dp[(i,j)] = res
        #         return res
        #     else:
        #         res = 1 + min(dfs(i+1, j+1), dfs(i, j+1), dfs(i+1, j))
        #         dp[(i,j)] = res
        #         return res
        # return dfs(0,0)