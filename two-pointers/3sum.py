class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        # sort
        nums.sort()
        n = len(nums)
        idx = 0
        # return nums
        while idx < n:
            if nums[idx] > 0:
                break
            if idx - 1 >= 0 and nums[idx-1] == nums[idx]:
                idx += 1
                continue
            target = -1 * nums[idx]
            i = idx + 1
            j = n - 1
            while i < j:
                if nums[i] + nums[j] == target:
                    res.append([nums[idx], nums[i], nums[j]])
                    i += 1
                    j -= 1
                    while j + 1 < n and j >= 0 and nums[j] == nums[j+1]:
                        j -= 1
                    while i - 1 >= 0 and i < n and nums[i-1] == nums[i]:
                        i += 1
                elif nums[i] + nums[j] > target:
                    j -= 1
                else:
                    i += 1

            idx += 1
            
        return res
            
        

        
        