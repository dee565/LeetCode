class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        m = len(heightMap)
        n = len(heightMap[0])

        if m <= 2 or n <= 2:
            return 0

        heap = []
        visited = [[False] * n for _ in range(m)]

        for i in range(m):
            heapq.heappush(heap, (heightMap[i][0], i, 0))
            heapq.heappush(heap, (heightMap[i][n - 1], i, n - 1))

            visited[i][0] = True
            visited[i][n - 1] = True

        for j in range(1, n - 1):
            heapq.heappush(heap, (heightMap[0][j], 0, j))
            heapq.heappush(heap, (heightMap[m - 1][j], m - 1, j))

            visited[0][j] = True
            visited[m - 1][j] = True

        water = 0

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        while heap:
            height, row, col = heapq.heappop(heap)

            for dr, dc in directions:
                nr = row + dr
                nc = col + dc

                if nr < 0 or nr >= m or nc < 0 or nc >= n:
                    continue

                if visited[nr][nc]:
                    continue

                visited[nr][nc] = True

                neighbor_height = heightMap[nr][nc]

                if neighbor_height < height:
                    water += height - neighbor_height

                new_height = max(height, neighbor_height)

                heapq.heappush(
                    heap,
                    (new_height, nr, nc)
                )

        return water
        