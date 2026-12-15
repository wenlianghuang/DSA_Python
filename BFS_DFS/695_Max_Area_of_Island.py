import typing import List

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        visited = set()
        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    max_area = max(max_area,self.dfs(grid,r,c,visited))
        return max_area

    def dfs(self,grid: List[List[int]], r: int, c: int, visited: set) -> int:
        if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or grid[r][c] == 0 or (r, c) in visited:
            return 0
        visited.add((r, c))
        return 1 + self.dfs(grid,r+1,c,visited) + self.dfs(grid,r-1,c,visited) + self.dfs(grid,r,c+1,visited) + self.dfs(grid,r,c-1,visited)