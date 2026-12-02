n, m = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(n)]

from collections import deque

queue = deque()
empty = []

for i in range(n):
    for j in range(m):
        if board[i][j] == 2:
            queue.append((i, j))
        elif board[i][j] == 0:
            empty.append((i, j))

def bfs(queue, arr):
    queue = queue.copy()
    while queue:
        
        x, y = queue.popleft()

        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            if 0 <= nx < n and 0 <= ny < m:
                if arr[nx][ny] == 0:
                    arr[nx][ny] = 2
                    queue.append((nx, ny))
    return sum(row.count(0) for row in arr)

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

from itertools import combinations

res = 0
for walls in combinations(empty, 3):
    arr = [row[:] for row in board]

    for x, y in walls:
        arr[x][y] = 1

    res = max(res, bfs(queue, arr))

print(res)
