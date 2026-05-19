import heapq

def get_max_gold(grid):
    m, n = len(grid), len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    max_gold = 0

    def ucs(x, y):
        nonlocal max_gold
        heap = []
        heapq.heappush(heap, (-grid[x][y], x, y, {(x, y)}))
        
        while heap:
            current_gold, r, c, visited = heapq.heappop(heap)
            current_gold = -current_gold
            max_gold = max(max_gold, current_gold)
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited and grid[nr][nc] > 0:
                    new_visited = set(visited)
                    new_visited.add((nr, nc))
                    heapq.heappush(heap, (-(current_gold + grid[nr][nc]), nr, nc, new_visited))

    for i in range(m):
        for j in range(n):
            if grid[i][j] > 0:
                ucs(i, j)

    return max_gold

 
grid = [
    [0, 6, 0],
    [5, 8, 7],
    [0, 9, 0]
]
print(get_max_gold(grid))   