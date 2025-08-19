class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = {}
        def dfs(i):
            if i >= n:
                return True
            if i in dp:
                return dp[i]
            res = False
            for word in wordDict:
                m = len(word)
                if i+m<=n and s[i:i+m] == word:
                    res = res or dfs(i+m)
                
            dp[i] = res
            return res

        return dfs(0)
            