from collections import deque


class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = {i: set() for i in range(n)}
        for n1, n2 in edges:
            graph[n1].add(n2)
            graph[n2].add(n1)

        def bfs(start):
            distances = {start: 0}
            queue = deque([start])

            while queue:
                node = queue.popleft()

                for neighbor in graph.get(node, []):
                    if neighbor not in distances:
                        distances[neighbor] = distances[node] + 1
                        queue.append(neighbor)

            return distances

        dist = {}
        minh = float("inf")
        for i in range(n):
            dist[i] = max(bfs(i).values())
            minh = min(minh, dist[i])

        return [i for i, v in dist.items() if v == minh]
