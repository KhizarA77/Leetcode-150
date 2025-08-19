class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        visited = [[False] * m for _ in range(n)]
        
        def dfs(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:
                return
            if grid[i][j] != "1":
                return
            if visited[i][j]:
                return
            visited[i][j] = True
            dfs(i+1, j)
            dfs(i, j+1)
            dfs(i-1, j)
            dfs(i, j-1)
    
        num_Islands = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1" and not visited[i][j]:
                    num_Islands += 1
                    dfs(i,j)
        return num_Islands