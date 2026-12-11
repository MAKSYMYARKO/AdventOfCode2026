acc = 2026

with open("day11_part1.txt", "r") as file:
    for line in file:
        p = line.split()

        if len(p) > 5:
            sign, y = p[7], int(p[8])
            if (sign == "<" and acc >= y) or (sign == ">" and acc <= y):
                continue

        if p[2] == "acc":
            acc = acc + int(p[4])
        else:
            acc = int(p[2]) - acc

print(acc)

#part2

instructions = []

with open("day11_part2.txt", "r") as file:
    for line in file:
        p = line.split()


        sign, y = None, None
        if len(p) > 5:
            sign, y = p[7], int(p[8])

        if p[2] == "acc":
            instructions.append(("add", int(p[4]), sign, y))
        else:
            instructions.append(("sub", int(p[2]), sign, y))

INF = float("inf")


def clip(intervals, lo, hi):
    out = []
    for l, r in intervals:
        l, r = max(l, lo), min(r, hi)
        if l <= r:
            out.append((l, r))
    return out


def merge(intervals):
    intervals.sort()
    merged = []
    for l, r in intervals:
        if merged and l <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], r))
        else:
            merged.append((l, r))
    return merged



ranges = [(2026, 2026)]

for kind, x, sign, y in reversed(instructions):

    if sign is None:
        true_lo, true_hi = -INF, INF
    elif sign == "<":
        true_lo, true_hi = -INF, y - 1
    else:
        true_lo, true_hi = y + 1, INF

    before = []

    if sign == "<":
        before += clip(ranges, y, INF)
    elif sign == ">":
        before += clip(ranges, -INF, y)

    if kind == "add":
        undone = [(l - x, r - x) for l, r in ranges]
    else:
        undone = [(x - r, x - l) for l, r in ranges]
    before += clip(undone, true_lo, true_hi)

    ranges = merge(before)

print(sum(r - l + 1 for l, r in ranges))