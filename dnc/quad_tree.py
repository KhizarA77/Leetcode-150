"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        def isValid(arr):
            val = arr[0][0]
            for i in range(len(arr)):
                for j in range(len(arr)):
                    if arr[i][j] != val:
                        return False
            return True

        
        
        def dnc(arr):
            if isValid(arr):
                val = arr[0][0]
                node = Node(val, True, None, None, None, None)
                return node
            # Split the array into 4 equal parts
            n = len(arr)
            mid = n // 2
            node = Node(0, False, None, None, None, None)

            topLeft = [row[:mid] for row in arr[:mid]]      
            topRight = [row[mid:] for row in arr[:mid]]     
            bottomLeft = [row[:mid] for row in arr[mid:]]   
            bottomRight = [row[mid:] for row in arr[mid:]]
            
            node.topLeft = dnc(topLeft)
            node.bottomLeft = dnc(bottomLeft)
            node.topRight = dnc(topRight)
            node.bottomRight = dnc(bottomRight)

            return node
        return dnc(grid)
        
        