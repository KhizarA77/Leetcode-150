class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numSet = dict()
        for i in range(0, len(nums)):
            numSet[nums[i]] = i
        
        for i in range(0, len(nums)):
            diff = target - nums[i]
            if diff in numSet and numSet[diff] != i:
                return [i, numSet[target - nums[i]]]
        