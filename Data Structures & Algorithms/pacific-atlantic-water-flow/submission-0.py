class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        max_x, max_y = len(heights), len(heights[0])
        
        def dfs(x, y, visited):
            directions = [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]

            currentHeight = heights[x][y]
            visited.add((x, y))

            for dx, dy in directions:
                mx, my = x + dx, y + dy

                if mx < 0 or mx >= max_x or my < 0 or my >= max_y or (mx, my) in visited or currentHeight > heights[mx][my]:
                    continue
                
                dfs(mx, my, visited)

        pacific, atlantic = set(), set()

        for i in range(max_x):
            for j in range(max_y):
                if i == 0 or j == 0:
                    dfs(i, j, pacific)
                if i == max_x - 1 or j == max_y - 1:
                    dfs(i, j, atlantic)

        return list(pacific & atlantic)