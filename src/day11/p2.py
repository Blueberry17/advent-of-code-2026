data = open("input.txt").readlines()


def calc_expr(num, parts):
    to_get = num
    neg = False

    for part in parts:
        if part == "-":
            neg = True
        elif part != "acc" and part != "+":
            if neg:
                to_get += int(part)
                neg = False
            else:
                to_get -= int(part)
        elif part == "acc" and neg:
            to_get *= -1

    return to_get


def undo(ranges, parts):
    previous_ranges = []
    for low, high in ranges:
        previous_low = calc_expr(low, parts)
        previous_high = calc_expr(high, parts)
        if previous_low > previous_high:
            previous_low, previous_high = previous_high, previous_low
        previous_ranges.append((previous_low, previous_high))
    return previous_ranges


def clip(ranges, minimum, maximum):
    clipped_ranges = []
    for low, high in ranges:
        clipped_low = max(low, minimum)
        clipped_high = min(high, maximum)
        if clipped_low <= clipped_high:
            clipped_ranges.append((clipped_low, clipped_high))
    return clipped_ranges


def merge(ranges):
    merged = []
    for low, high in sorted(ranges):
        if merged and low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
        else:
            merged.append((low, high))
    return merged


ranges = [(2026, 2026)]

for line in map(lambda x: x.strip("\n")[6:], data[::-1]):
    parts = line.split()

    if "if" not in parts:
        ranges = merge(undo(ranges, parts))

    else:
        i = parts.index("if")
        eq, cond = parts[:i], parts[i+1:]
        op, val = cond[1], int(cond[2])

        if op == "<":
            true, false = (float("-inf"), val - 1), (val, float("inf"))
        else:
            true, false = (val + 1, float("inf")), (float("-inf"), val)

        ranges = merge(clip(undo(ranges, eq), *true) + clip(ranges, *false))

print(sum(hi - lo + 1 for lo, hi in ranges))
