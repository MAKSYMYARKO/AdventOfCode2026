from fractions import Fraction
from sympy import SparseMatrix, Matrix, linsolve
#part1

with open("day7_part1.txt", "r") as file:
    lines = file.read().splitlines()

locations = {}
positions = {}

for line in lines:
    name, instruction = line.split(" is ")
    locations[name] = instruction


def find_position(name):
    if name in positions:
        return positions[name]

    instruction = locations[name]

    if instruction.startswith("at "):
        x, y = instruction[3:].split(",")
        x = Fraction(x)
        y = Fraction(y)

    elif " from " in instruction:
        offset, point = instruction.split(" from ")
        dx, dy = map(int, offset.split(","))

        x, y = find_position(point)

        x += dx
        y += dy

    elif instruction.startswith("between "):
        a, b = instruction[8:].split(" and ")

        x1, y1 = find_position(a)
        x2, y2 = find_position(b)

        x = (x1 + x2) / 2
        y = (y1 + y2) / 2

    positions[name] = (x, y)

    return x, y


x, y = find_position("SHOVEL")

print(f"{x},{y}")


#part2


with open("day7_part2.txt", "r") as file:
    lines = file.read().splitlines()

names = set()

for line in lines:
    for word in line.split():
        if word.isalpha() and word.isupper():
            names.add(word)

names = sorted(names)

indexes = {}

for i in range(len(names)):
    indexes[names[i]] = i

matrix = SparseMatrix(len(lines), len(names), {})
values_x = []
values_y = []

for i in range(len(lines)):
    name, instruction = lines[i].split(" is ")

    matrix[i, indexes[name]] = 1

    if instruction.startswith("at "):
        x, y = map(int, instruction[3:].split(","))

    elif " from " in instruction:
        offset, point = instruction.split(" from ")
        x, y = map(int, offset.split(","))

        matrix[i, indexes[point]] -= 1

    elif instruction.startswith("between "):
        a, b = instruction[8:].split(" and ")

        matrix[i, indexes[name]] = 2
        matrix[i, indexes[a]] -= 1
        matrix[i, indexes[b]] -= 1

        x = 0
        y = 0

    values_x.append(x)
    values_y.append(y)

result_x = next(iter(linsolve((matrix, Matrix(values_x)))))
result_y = next(iter(linsolve((matrix, Matrix(values_y)))))

x = result_x[indexes["X"]]
y = result_y[indexes["X"]]

print(f"{x},{y}")