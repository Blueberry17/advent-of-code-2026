import itertools

data = open("input.txt").read().split()

total = 0
for barcode in data:
    for i in range(1, len(barcode)+1):
        possible = list(itertools.product("roygbv", repeat=i))
        for seq in possible:
            new = ""
            index = 0
            match = True
            while match and len(new) < len(barcode):
                for char in seq:
                    if index >= len(barcode) or barcode[index] == "?" or char == barcode[index]:
                        new += char
                        index += 1
                    else:
                        match = False
            if match:
                total += len(seq)
                break
        if match:
            break

print(total)
