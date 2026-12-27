from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [
            (-1, 0),
            (1, 0),
            (0, 1),
            (0, -1)
        ]

        max_x, max_y = len(grid), len(grid[0])

        queue = deque()
        fresh = 0
        for i, col in enumerate(grid):
            for j, val in enumerate(col):
                if val == 2:
                    queue.append(((i, j), 0))
                if val == 1:
                    fresh += 1
        
        if fresh == 0:
            return 0
        
        minute = -1
        while queue:
            (x, y), m = queue.popleft()
            for dx, dy in directions:
                mx, my = x + dx, y + dy

                if mx < 0 or mx >= max_x or my < 0 or my >= max_y or grid[mx][my] != 1:
                    continue
                queue.append(((mx, my), m + 1))
                grid[mx][my] = 2
                minute = m + 1
            
        for i, col in enumerate(grid):
            for j, val in enumerate(col):
                if val == 1:
                    return -1
        
        return minute if minute > 0 else -1