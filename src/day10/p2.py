import heapq

grids = open("input.txt").read().split("\n\n")


def bfs(grid):
    starts = ""
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == "@":
                starts += f"({x}, {y});"

    goals = [(x, y) for y, row in enumerate(grid) for x, cell in enumerate(row) if cell == "S"]

    def heuristic(positions):
        return max(min(abs(x - gx) + abs(y - gy) for gx, gy in goals) for x, y in positions)

    def parse(state):
        return [tuple(map(int, p[1:-1].split(","))) for p in state.split(";")[:-1]]

    q = [(heuristic(parse(starts)), 0, starts)]
    seen = {starts}

    while q:
        _, steps, starts = heapq.heappop(q)
        starts = starts.split(";")[:-1]
        valid = True

        for start in starts:
            x, y = map(int, start[1:-1].split(","))
            if grid[y][x] != "S":
                valid = False
        if valid:
            return steps

        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            new_starts = ""

            for start in starts:
                x, y = map(int, start[1:-1].split(","))
                nx, ny = x + dx, y + dy
                if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] != "#":
                    new_starts += f"({nx}, {ny});"
                else:
                    new_starts += f"({x}, {y});"

            if new_starts not in seen:
                seen.add(new_starts)
                heapq.heappush(q, (steps + 1 + heuristic(parse(new_starts)), steps + 1, new_starts))

    return None


total = 1
for grid in grids:
    current_total = 0
    rows = grid.split("\n")
    current_total += bfs(rows)
    total *= current_total
    print(current_total)
print(total)
