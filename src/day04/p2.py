data = open("input.txt").read().split()

barcode = "".join(data)

colours = "roygbv"

for n in range(1, len(barcode) + 1):
    pattern = ["?"] * n
    valid = True

    for i, char in enumerate(barcode):
        if char == "?":
            continue
        pos = i % n
        if pattern[pos] == "?":
            pattern[pos] = char
        elif pattern[pos] != char:
            valid = False
            break

    if valid:
        print(n)
        break