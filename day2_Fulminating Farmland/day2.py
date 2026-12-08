#part1
with open("day2_part1.txt", "r") as file:
    instructions = file.read().strip()

colors = "roygbv"
position = 0
distance = 0

for i in instructions:
    position += 1
    distance += 1

    while colors[position % 6] != i:
        position += 1
        distance += 1

print(distance)

#part2

with open("day2_part2.txt", "r") as file:
    instructions = file.read().strip()

colors = "roygbv"
position = 0
distance = 0

how_much = {}

for i in colors:
    how_much[i] = instructions.count(i)

for i in range(len(instructions)):
    for step in range(6, 0, -1):
        color = colors[(position + step) % 6]

        if how_much[color] > 0:
            how_much[color] -= 1
            position += step
            distance += step
            break

print(distance)