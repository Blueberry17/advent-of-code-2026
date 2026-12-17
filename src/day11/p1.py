data = open("example.txt").readlines()

acc = 2026
for line in data:
    line = line.strip("\n")
    if "if" in line:
        line += " else acc"
    acc = eval(line[6:])

print(acc)
