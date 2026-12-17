data = open("input.txt").read().split()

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

total = 0
scores = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
for y, row in enumerate(data):
    for x, char in enumerate(row):
        if char != "#" and char != ".":
            position = 1 + y + 1000 * x
            total += position * scores[char]

print(total)
