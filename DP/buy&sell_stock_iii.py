class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        n = len(prices)
        dp = {}
        def dfs(i, buying, numOfTransactions):
            if numOfTransactions >= 2:
                return 0
            if i >= n:
                return 0
            if (i, buying, numOfTransactions) in dp:
                return dp[(i, buying, numOfTransactions)]
            if buying:
                # Buy or Pass
                res = max(-prices[i] + dfs(i+1, False, numOfTransactions), dfs(i+1, True, numOfTransactions))
                dp[(i, buying, numOfTransactions)] = res
                return res
            else:
                # Sell or Pass
                res = max(prices[i] + dfs(i+1, True, numOfTransactions+1), dfs(i+1, False, numOfTransactions))
                dp[(i, buying, numOfTransactions)] = res
                return res

        return dfs(0, True, 0)