data = open("example.txt").readlines()

lines = {}
for line in data:
    if "+" in line:
        line = line.replace("+","")
    parts = line.split()
    if "," in parts[-1]:
        lines[parts[0]] = (parts[-1])
    elif parts[-2] == "from":
        lines[parts[0]] = f"{parts[-1]} + {parts[-3]}"
    else:
        lines[parts[0]] = f"0.5 * {parts[-1]} + 0.5 * {parts[-3]}"


def search(current):
    if "+" not in lines[current]:
        return lines[current]

    expression = ""
    for term in lines[current].split():
        if term in lines:
            if "+" not in lines[term]:
                expression += lines[term]
            else:
                expression += search(term)
        else:
            expression += term

    terms = expression.split("+")

    if "0.5" in terms[0]:
        term = terms[0].split(",")
        x, y = 0.5 * float(term[0].replace("0.5*","")), 0.5 * float(term[1])
    else:
        x, y = map(float, terms[0].split(","))

    for term in terms[1:]:
        if term != "":
            dx, dy = term.split(",")
            if "0.5" in dx:
                x += 0.5 * float(dx.replace("0.5*",""))
                y += 0.5 * float(dy)
            else:
                x += float(dx)
                y += float(dy)

    if int(x) == x:
        x = int(x)
    if int(y) == y:
        y = int(y)

    return f"{x},{y}"


print(search("SHOVEL"))
