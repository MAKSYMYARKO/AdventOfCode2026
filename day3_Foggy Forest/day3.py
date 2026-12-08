#part1
with open("day3_part1.txt", "r") as file:
    forest = file.read().splitlines()

height = len(forest)
width = len(forest[0])
result = 0

for y in range(height):
    for x in range(width):
        if forest[y][x] == "#":
            for size in range(1, min(height - y, width - x)):
                if (forest[y][x + size] == "#" and
                    forest[y + size][x] == "#" and
                    forest[y + size][x + size] == "#"):

                    result += 1

print(result)



#part2

with open("day3_part2.txt", "r") as file:
    forest = file.read().splitlines()

trees = set()
result2 = 0

for y in range(len(forest)):
    for x in range(len(forest[y])):
        if forest[y][x] == "#":
            trees.add((x, y))

for x1, y1 in trees:
    for x2, y2 in trees:
        dx = x2 - x1
        dy = y2 - y1

        if dx <= 0 or dy < 0:
            continue

        x3 = x1 - dy
        y3 = y1 + dx

        x4 = x2 - dy
        y4 = y2 + dx

        if (x3, y3) in trees and (x4, y4) in trees:
            result2 += 1

print(result2)