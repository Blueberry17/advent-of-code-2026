import itertools

data = open("input.txt").read().split()

score = 0
for y_index, line in enumerate(data):
    for x_index, char in enumerate(line):
        if char == "#":
            maximum = max(len(line)-x_index, len(data)-y_index)
            directions = list(itertools.product(range(1, maximum), repeat=2))

            for dx, dy in directions:
                try:
                    if (data[y_index + dy][x_index + dx] == "#" and data[y_index + dx][x_index - dy] == "#" and
                            data[y_index + dx + dy][x_index - dy + dx]) == "#" and x_index - dy >= 0 and \
                            x_index - dy + dx >= 0:
                        score += 1
                except IndexError:
                    pass

            dx = dy = 1
            while x_index + dx < len(line) and y_index + dy < len(data):
                if (data[y_index + dy][x_index + dx] == "#" and data[y_index + dy][x_index] == "#" and
                        data[y_index][x_index + dx]) == "#":
                    score += 1
                dx += 1
                dy += 1
print(score)
