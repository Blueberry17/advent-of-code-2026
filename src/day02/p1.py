steps = open("input.txt").read().split()[0]

data = "roygbv"
index = 0
total = 0
pos = 0
while index < len(steps):
    pos += 1
    char = steps[index]
    while data[pos % 6] != char:
        pos += 1
        total += 1
    total += 1
    index += 1

print(total)
