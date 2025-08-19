class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy_at = 100000
        for price in prices:
            profit = price - buy_at
            if profit < 0:
                buy_at = price
            if profit > max_profit:
                max_profit = profit

        return max_profit