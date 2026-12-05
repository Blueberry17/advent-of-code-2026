data = open("input.txt").read().split()

for i in data:
    if "*" in i:
        mult = i
        break

representations = set()

def process_combination(current, allowed):
    to_add = []
    for part in data:
        new_allowed = []
        new_current = current

        if "x" in allowed and part[1:-1].isdigit():
            new_current = int(str(new_current) + part[1:-1])

        elif "->" in part:
            a, b = part[1:-1].split("->")
            new = ""
            for i in str(new_current):
                if i == a:
                    new += b
                else:
                    new += i
            new_current = int(new)

        elif new_current != 0:
            if "[oct]" in allowed and part == "[oct]":
                new_current = int(oct(new_current)[2:])

            elif "[bksp]" in allowed and part == "[bksp]":
                if new_current < 10:
                    new_current = 0
                else:
                    new_current = int(str(new_current)[:-1])

            elif "*" in allowed and "*" in part:
                new_current *= int(part[2:-1])

            elif "/" in part:
                new_current //= int(part[2:-1])

        if new_current * int(mult[2:-1]) < 10000:
            new_allowed.append("*")
        if new_current <= 4095:
            new_allowed.append("[oct]")
        if new_current < 1000:
            new_allowed.append("x")
        if new_current >= 10:
            new_allowed.append("[bksp]")

        if new_current < 10000:
            to_add.append((new_current, new_allowed))
    return to_add

to_add = [(0, ["x"])]
while to_add:
    current = to_add.pop(0)
    new = process_combination(current[0], current[1])
    for item in new:
        if item[0] not in representations:
            representations.add(item[0])
            to_add.append(item)

print(sum(representations))