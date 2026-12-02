steps = open("input.txt").read().split()[0]
steps = {i:steps.count(i) for i in set(steps)}

data = "roygbv"
total = 0
pos = 1

while max(steps.values()) > 0:
    start_pos = pos
    seen = {}
    distances = dict()
    for i in steps:
        if i in seen or steps[i] <= 0:
            continue
        seen[i] = True
        pos = start_pos
        while data[pos % 6] != i:
            pos += 1
        distances[i] = pos - start_pos + 1

    distance = max(distances, key=distances.get)
    total += distances[distance]
    pos = start_pos + distances[distance]
    steps[distance] -= 1

print(total)
