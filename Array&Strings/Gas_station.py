class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        total = 0
        potential = 0
        if sum(gas) < sum(cost):
            return -1

        for i in range(0, n):
            total += gas[i] - cost[i]
            if total < 0:
                total = 0
                potential = i + 1
        
        return potential