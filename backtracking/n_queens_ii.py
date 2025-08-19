class Solution:
    def totalNQueens(self, n: int) -> int:
        count = 0
        colMap = set()
        posDiag = set()
        negDiag = set()
        
        def backtrack(r):
            if r == n:
                nonlocal count
                count += 1
                return
            if r > n:
                return
            for c in range(n):
                if c in colMap or (r-c) in posDiag or (r+c) in negDiag:
                    continue
                # Place queen at [row][c]
                colMap.add(c)
                posDiag.add((r-c))
                negDiag.add((r+c))
                backtrack(r + 1)
                colMap.remove(c)
                posDiag.remove((r-c))
                negDiag.remove((r+c))
        backtrack(0)
        return count
            