class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # Start at end. 
        i = m - 1
        j = n - 1
        curr = m + n - 1
        while j >= 0 and i >= 0:
            if nums2[j] > nums1[i]:
                nums1[curr] = nums2[j]
                j -= 1
            else:
                nums1[curr] = nums1[i]
                i -= 1
            curr -= 1
        while j >= 0:
            nums1[curr] = nums2[j]
            j -= 1
            curr -= 1