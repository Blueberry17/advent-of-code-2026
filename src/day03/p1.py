data = open("input.txt").read().split()

score = 0
for y_index, line in enumerate(data):
    for x_index, char in enumerate(line):
        if char == "#":
            dx = dy = 1
            while x_index + dx < len(line) and y_index + dy < len(data):
                if (data[y_index + dy][x_index + dx] == "#" and data[y_index + dy][x_index] == "#" and
                        data[y_index][x_index + dx]) == "#":
                    score += 1
                dx += 1
                dy += 1
print(score)
