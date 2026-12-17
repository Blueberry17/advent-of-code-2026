from collections import deque

grids = open("input.txt").read().split("\n\n")


def bfs(grid):
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == "@":
                start_x, start_y = x, y

    q = deque([((start_x, start_y), 0)])
    seen = {(start_x, start_y)}

    while q:
        (x, y), steps = q.popleft()
        if grid[y][x] == "S":
            return steps
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] != "#" and (nx, ny) not in seen:
                seen.add((nx, ny))
                q.append(((nx, ny), steps + 1))

    return None


total = 1
for grid in grids:
    current_total = 0
    rows = grid.split("\n")
    robots = 0
    for row in rows:
        robots += row.count("@")

    length = len(rows[0])//robots
    for i in range(robots):
        current = []
        for row in rows:
            current.append(row[i*length: i*length + length + 1])

        current_total += bfs(current)

    total *= current_total

print(total)
