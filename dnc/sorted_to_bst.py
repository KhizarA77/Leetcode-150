# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        
        # Recursively find median of left and right. Elements to left of median go in left sub-tree
        # Right go to right sub-tree
        
        def recurse(arr):
            if len(arr) == 0:
                return None
            
            median_idx = len(arr) // 2
            median = arr[median_idx]
            node = TreeNode()
            node.val = median
            node.left = recurse(arr[:median_idx])
            node.right = recurse(arr[median_idx+1:])
            return node
        return recurse(nums)