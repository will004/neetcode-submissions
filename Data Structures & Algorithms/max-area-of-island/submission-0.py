class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        max_r, max_c = len(grid), len(grid[0])

        directions = [
            (-1, 0),
            (1, 0),
            (0, 1),
            (0, -1)
        ]

        visited = set()
        def dfs(x, y, grid, area):
            visited.add((x, y))

            for dx, dy in directions:
                mx, my = x + dx, y + dy

                if mx < 0 or mx >= max_r or my < 0 or my >= max_c or grid[mx][my] == 0 or (mx, my) in visited:
                    continue
                area = dfs(mx, my, grid, area + 1)
            return area

        for i, col in enumerate(grid):
            for j, val in enumerate(col):
                if (i,j) in visited or val == 0:
                    continue
                current_area = dfs(i, j, grid, 1)
                max_area = max(max_area, current_area)
                
        return max_area