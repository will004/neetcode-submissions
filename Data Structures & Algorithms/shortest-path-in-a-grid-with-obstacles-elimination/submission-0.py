from collections import deque

class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:
        max_x, max_y = len(grid), len(grid[0])

        queue = deque([(0, 0, k, 0)])
        visited = set((0, 0, k))

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while queue:
            x, y, q, d = queue.popleft()

            if x == max_x - 1 and y == max_y - 1:
                return d
            
            for dx, dy in directions:
                mx, my = x + dx, y + dy

                # neighbor border check
                if mx < 0 or mx >= max_x or my < 0 or my >= max_y:
                    continue
                
                # neighbor obstacle check
                next_quota = q
                if grid[mx][my] == 1:
                    next_quota = q - 1
                
                if next_quota < 0:
                    continue
                
                # visited check
                if (mx, my, next_quota) in visited:
                    continue
                
                visited.add((mx, my, next_quota))
                queue.append((mx, my, next_quota, d + 1))

        return -1