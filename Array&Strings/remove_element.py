class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Swap last value with val
        n = len(nums)
        last = n - 1
        curr = 0
        while curr < n and nums[curr] != '_':
            if nums[last] == val:
                nums[last] = '_'
                last -= 1
                continue
            if nums[curr] == val:
                nums[curr] = nums[last]
                nums[last] = '_'
                last -= 1
            curr += 1
        return len(nums[0:curr])