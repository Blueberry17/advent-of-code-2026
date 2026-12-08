from math import isqrt

data = open("input.txt").read().split()

seed = data[1]
start = int(data[4]) + 100000000000000
length = int(data[7])


def char_at(position):
    while position >= len(seed):
        offset = position - len(seed)
        count = (1 + isqrt(8 * offset + 1)) // 2
        offset_in_block = offset - count * (count - 1) // 2
        position = 2 * count - 2 - offset_in_block

    return seed[position]


answer = ""
for i in range(length):
    position = start - 1 + i
    answer += char_at(position)

print(answer)
