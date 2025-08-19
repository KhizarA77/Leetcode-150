class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        candies = [1] * n

        if n == 1:
            return 1
        
        for i in range(1, n-1):
            if ratings[i] > ratings[i-1] and candies[i] <= candies[i-1]:
                candies[i] = candies[i-1] + 1
        # Right side
        for i in range(n-2, 0, -1):
            if ratings[i] > ratings[i+1] and candies[i] <= candies[i+1]:
                candies[i] = candies[i+1] + 1
        # Now check first and last
        if ratings[0] > ratings[1] and candies[1] >= candies[0]:
            candies[0] = candies[1] + 1
        
        if ratings[n-1] > ratings[n-2] and candies[n-2] >= candies[n-1]:
            candies[n-1] = candies[n-2] + 1
        
        return sum(candies)