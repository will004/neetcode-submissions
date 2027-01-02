from collections import deque, defaultdict

class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        redGraph, blueGraph = defaultdict(list), defaultdict(list)

        for f, t in redEdges:
            redGraph[f].append(t)
        for f, t in blueEdges:
            blueGraph[f].append(t)

        output = [-1 for _ in range(n)]

        queue = deque([(0, 0, 'b'), (0, 0, 'r')])
        visited = set([(0, 'b'), (0, 'r')])

        while queue:
            currNode, distance, currColor = queue.popleft()
            if output[currNode] == -1:
                output[currNode] = distance

            if currColor == 'r':
                # neighbor must be blue
                for neighbor in blueGraph[currNode]:
                    if (neighbor, 'b') in visited:
                        continue
                    queue.append((neighbor, distance + 1, 'b'))
                    visited.add((neighbor, 'b'))
            else:
                # neighbor must be red
                for neighbor in redGraph[currNode]:
                    if (neighbor, 'r') in visited:
                        continue
                    queue.append((neighbor, distance + 1, 'r'))
                    visited.add((neighbor, 'r'))

        return output