data = open("input.txt").read().split()

current = data[1]
start = int(data[4])
length = int(data[7])
count = 1
index = 0

while len(current) < (start + length):
    to_add = ""
    for i in range(count):
        to_add = current[index + i] + to_add
    current += to_add
    count += 1
    index += 1

print(current[start - 1: start + length - 1])
