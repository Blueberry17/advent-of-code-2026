import itertools

data = open("input.txt").read().split()

representations = set()
possible = list(itertools.product(data, repeat=3))

for comb in possible:
    current = 0
    for part in comb:
        if part[1:-1].isdigit():
            current = int(str(current) + part[1:-1])

        elif "->" in part:
            a, b = part[1:-1].split("->")
            new = ""
            for i in str(current):
                if i == a:
                    new += b
                else:
                    new += i
            current = int(new)

        elif current != 0:
            if part == "[oct]":
                current = int(oct(current)[2:])

            elif part == "[bksp]":
                if current < 10:
                    current = 0
                else:
                    current = int(str(current)[:-1])

            elif "*" in part:
                current *= int(part[2:-1])

            elif "/" in part:
                current //= int(part[2:-1])

    representations.add(current)

print(sum(representations))