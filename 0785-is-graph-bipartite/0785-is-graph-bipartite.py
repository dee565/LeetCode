class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n = len(graph)
        vis = [0] * n
        for i in range(n):
            if not vis[i] and not self.dfs(graph, vis, i, 1):
                return False
        return True

    def dfs(self, graph: List[List[int]], vis: List[int], i: int, color: int) -> bool:
        if vis[i]:
            return vis[i] == color
        vis[i] = color
        for j in graph[i]:
            if not self.dfs(graph, vis, j, -color):
                return False
        return True
        