data = open("input.txt").read().split()


def fill_confirmed(data):
    changed = True
    while changed:
        changed = False
        for y, row in enumerate(data):
            for x, char in enumerate(row):
                if char == ".":
                    blocked = [""] * 4
                    if y-1 < 0 or data[y-1][x] == "#":
                        blocked[0] = "x"
                    elif data[y-1][x] == "F" or data[y-1][x] == "7" or data[y-1][x] == "|":
                        blocked[0] = "i"
                    elif data[y-1][x] != ".":
                        blocked[0] = "x"

                    if x+1 >= len(row) or data[y][x+1] == "#":
                        blocked[1] = "x"
                    elif data[y][x+1] == "-" or data[y][x+1] == "J" or data[y][x+1] == "7":
                        blocked[1] = "i"
                    elif data[y][x+1] != ".":
                        blocked[1] = "x"

                    if y+1 >= len(data) or data[y+1][x] == "#":
                        blocked[2] = "x"
                    elif data[y+1][x] == "L" or data[y+1][x] == "|" or data[y+1][x] == "J":
                        blocked[2] = "i"
                    elif data[y+1][x] != ".":
                        blocked[2] = "x"

                    if x-1 < 0 or data[y][x-1] == "#":
                        blocked[3] = "x"
                    elif data[y][x-1] == "-" or data[y][x-1] == "L" or data[y][x-1] == "F":
                        blocked[3] = "i"
                    elif data[y][x-1] != ".":
                        blocked[3] = "x"

                    if blocked.count("") <= 2:
                        shapes = {(0, 2): "|", (1, 3): "-", (1, 2): "F", (2, 3): "7",(0, 1): "L", (0, 3): "J"}
                        must = tuple(d for d in range(4) if blocked[d] == "i")
                        can = tuple(d for d in range(4) if blocked[d] != "x")
                        res = shapes.get(must if len(must) == 2 else can, ".")
                        if res != ".":
                            changed = True
                        data[y] = data[y][:x] + res + data[y][x+1:]

    return data


def complete(data):
    for i in data:
        for j in i:
            if j == ".":
                return False
    return True


def collapse(data):
    new = ""
    for row in data:
        for char in row:
            new += char
    return new


def allowed(data):
    allowed_grid = []
    for j in range(len(data)):
        row = []
        for i in range(len(data[0])):
            if data[j][i] != ".":
                row.append(None)

            else:
                dirs = ""
                if j > 0 and data[j-1][i] in [".", "|", "7", "F"]:
                    dirs += "u"
                if j < len(data)-1 and data[j+1][i] in [".", "|", "L", "J"]:
                    dirs += "d"
                if i > 0 and data[j][i-1] in [".", "-", "F", "L"]:
                    dirs += "l"
                if i < len(data[0])-1 and data[j][i+1] in [".", "-", "7", "J"]:
                    dirs += "r"

                values = ""
                if "u" in dirs and "d" in dirs:
                    values += "|"
                if "l" in dirs and "r" in dirs:
                    values += "-"
                if "u" in dirs and "l" in dirs:
                    values += "J"
                if "u" in dirs and "r" in dirs:
                    values += "L"
                if "d" in dirs and "l" in dirs:
                    values += "7"
                if "d" in dirs and "r" in dirs:
                    values += "F"
                row.append(values)

        allowed_grid.append(row)
    return allowed_grid


def single_cycle(data):
    moves = {"|": [(-1, 0), (1, 0)], "-": [(0, -1), (0, 1)], "F": [(1, 0), (0, 1)],
             "7": [(1, 0), (0, -1)], "L": [(-1, 0), (0, 1)], "J": [(-1, 0), (0, -1)]}
    cells = [(y, x) for y, row in enumerate(data) for x, c in enumerate(row) if c in moves]
    total = sum(c != "#" for row in data for c in row)

    def links(p):
        return [(p[0] + dy, p[1] + dx) for dy, dx in moves[data[p[0]][p[1]]]]

    for p in cells:
        for q in links(p):
            if not (0 <= q[0] < len(data) and 0 <= q[1] < len(data[0])):
                return False
            c = data[q[0]][q[1]]
            if c == "#" or (c in moves and p not in links(q)):
                return False

    seen = set()
    for start in cells:
        if start in seen:
            continue

        prev, cur, length, closed = start, links(start)[0], 1, False
        seen.add(start)

        while True:
            if cur == start:
                closed = True
                break
            if data[cur[0]][cur[1]] not in moves:
                break
            seen.add(cur)
            nxt = [q for q in links(cur) if q != prev]
            prev, cur, length = cur, nxt[0], length + 1

        if closed and length != total:
            return False

    return True


def dfs_backtracking(current_data):
    if not single_cycle(current_data):
        return None
    if complete(current_data):
        return current_data

    allowed_grid = allowed(current_data)

    best = None
    for y, row in enumerate(allowed_grid):
        for x, options in enumerate(row):
            if options is not None:
                if best is None or len(options) < len(best[2]):
                    best = (y, x, options)

    y, x, options = best
    for possible in options:
        new_data = current_data.copy()
        new_data[y] = new_data[y][:x] + possible + new_data[y][x+1:]
        new_data = fill_confirmed(new_data)
        result = dfs_backtracking(new_data)
        if result is not None:
            return result

    return None


data = fill_confirmed(data)
final = dfs_backtracking(data)

total = 0
scores = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
for y, row in enumerate(final):
    for x, char in enumerate(row):
        if char != "#" and char != ".":
            position = 1 + y + 1000 * x
            total += position * scores[char]

print(total)
