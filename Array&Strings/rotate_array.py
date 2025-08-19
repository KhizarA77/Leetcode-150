class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Trying another approach
        # Reverse the list
        n = len(nums) - 1
        k =  k % (n+1)
        def reverse(start: int, end: int):
            l = start
            r = end
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
        
        reverse(0, n)
        reverse(0, k-1)
        reverse(k, n)