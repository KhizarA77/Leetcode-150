class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1
        L = 1
        prev = nums[0]
        for i in range(1, len(nums)):
            if prev != nums[i]:
                k += 1
                nums[L] = nums[i]
                L += 1
                prev = nums[i]
            
        return k