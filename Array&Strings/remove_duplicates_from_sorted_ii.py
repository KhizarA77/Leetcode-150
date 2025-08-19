class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        curr = 0
        prev = nums[0]
        L = 0 
        n = len(nums)
        count = 0
        while curr < n:
            if prev == nums[curr]:
                count += 1
            else:
                if count >= 2:
                    # Insert at L and L + 1
                    nums[L] = prev
                    nums[L + 1] = prev
                    L += 2
                else:
                    nums[L] = prev
                    L += 1
                prev = nums[curr]
                count = 1
            curr += 1
        if count >= 2:
            nums[L] = prev
            nums[L + 1] = prev
            L += 2
        else:
            nums[L] = prev
            L += 1
        return L