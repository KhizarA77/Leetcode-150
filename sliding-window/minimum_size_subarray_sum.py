class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_length = (10 ** 5) + 1
        n = len(nums)
        l, r = 0, 0
        total = 0
        while r <= n:
            
            if total >= target:
                min_length = min(min_length, r-l)
                total = total - nums[l]
                l += 1
                continue
            else:
                if r != n:
                    total += nums[r]
                    r += 1
                else:
                    break
        return min_length if min_length != (10 ** 5) + 1 else 0 
        