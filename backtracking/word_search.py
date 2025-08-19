class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])

        def backtrack(i, j, k):
            if k == len(word):
                return True
            if i < 0 or i >= m or j < 0 or j >= n:
                return False
            if board[i][j] == '#':
                return False
            # Find first and then recurse
            if board[i][j] != word[k]:
                return False

            temp = board[i][j]
            board[i][j] = '#'
            # Only 4 directions: up, down, left, right
            res = (backtrack(i+1, j, k+1) or 
                   backtrack(i-1, j, k+1) or 
                   backtrack(i, j+1, k+1) or 
                   backtrack(i, j-1, k+1))
            board[i][j] = temp
            return res
            
        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    seen = set()
                    res = backtrack(i,j,0)
                    if res:
                        return True
        return False