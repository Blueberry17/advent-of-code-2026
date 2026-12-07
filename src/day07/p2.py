import numpy as np

data = open("input.txt").readlines()

a = []
b = []

columns = {}
for line in data:
    parts = line.split()
    names = [parts[0]]
    if parts[-2] == "from":
        names.append(parts[-1])
    elif parts[-2] == "and":
        names += [parts[-3], parts[-1]]
    for name in names:
        columns.setdefault(name, len(columns))

for line in data:
    line = line.replace("+", "")
    parts = line.split()
    equation = np.zeros(len(columns))
    index = columns[parts[0]]

    if "," in parts[-1]:
        equation[index] = 1
        b.append(list(map(int, parts[-1].split(","))))

    elif parts[-2] == "from":
        equation[index] += 1
        equation[columns[parts[-1]]] -= 1
        b.append(list(map(int, parts[2].split(","))))

    else:
        equation[index] -= 1
        equation[columns[parts[-1]]] += 0.5
        equation[columns[parts[-3]]] += 0.5
        b.append([0, 0])

    a.append(equation)

solution = np.linalg.lstsq(np.array(a), np.array(b))[0]
x, y = solution[columns["X"]]
print(f"{round(x)},{round(y)}")
