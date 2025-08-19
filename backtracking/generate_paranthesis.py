class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        
        def backtrack(curr, numOfOpening, numOfClosing):
            if numOfOpening == n and numOfClosing == n:
                res.append(curr)
                return
            
            if numOfOpening < n:
                backtrack(curr + '(', numOfOpening + 1, numOfClosing)
            
            if numOfClosing < numOfOpening:
                backtrack(curr + ')', numOfOpening, numOfClosing + 1)
        
        backtrack('', 0, 0)
        return res