#part1

with open("day9_part1.txt", "r") as file:
    board = file.read().splitlines()

    for i in range(len(board)):
        board[i] = list(board[i])

connections = {
    "|": ["up","down"],
    "-": ["left","right"],
    "F": ["down","right"],
    "7": ["down","left"],
    "L": ["up","right"],
    "J": ["up","left"]
}

directions = {
    "up": (0, -1),
    "down": (0, 1),
    "left": (-1, 0),
    "right": (1, 0)
}

times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

opposite = {
    "up": "down",
    "down": "up",
    "left": "right",
    "right": "left"
}

def check_symbol(x, y, symbol):
    for direction in directions:
        dx, dy = directions[direction]

        nx = x + dx
        ny = y + dy

        connected = direction in connections[symbol]

        if nx < 0 or ny < 0 or nx >= len(board[0]) or ny >= len(board):
            if connected:
                return False
            continue

        neighbour = board[ny][nx]

        if neighbour == "#":
            if connected:
                return False

        elif neighbour == ".":
            continue

        elif neighbour in connections:
            neighbour_connected = opposite[direction] in connections[neighbour]

            if connected != neighbour_connected:
                return False

    return True

changed = True

while changed:
    changed = False
    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] == ".":
                possible = []
                for symbol in connections:
                    check = check_symbol(x, y, symbol)

                    if check == True:
                        possible.append(symbol)
                if len(possible) == 1:
                    board[y][x] = possible[0]
                    changed = True


for row in board:
    print("".join(row))


result = 0

for y in range(len(board)):
    for x in range(len(board[y])):
        symbol = board[y][x]

        if symbol in times:
            result += times[symbol] * (1 + y + 1000 * x)

print(result)


# part2

with open("day9_part2.txt", "r") as file:
    board = file.read().splitlines()

    for i in range(len(board)):
        board[i] = list(board[i])

points = set()

for y in range(len(board)):
    for x in range(len(board[y])):
        if board[y][x] != "#":
            points.add((x, y))

edges = {}
neighbours = {}

for p in points:
    neighbours[p] = []

for x, y in points:
    for direction in directions:
        dx, dy = directions[direction]

        p = (x, y)
        q = (x + dx, y + dy)

        if q not in points:
            continue

        edge = tuple(sorted((p, q)))

        neighbours[p].append((direction, edge))

        if edge not in edges:
            edges[edge] = -1

        if board[y][x] in connections:
            edges[edge] = int(
                direction in connections[board[y][x]]
            )

parent = {}
size = {}

for p in points:
    parent[p] = p
    size[p] = 1


def root(p):
    while parent[p] != p:
        parent[p] = parent[parent[p]]
        p = parent[p]

    return p


def merge(a, b):
    a = root(a)
    b = root(b)

    if a != b:
        if size[a] < size[b]:
            a, b = b, a

        parent[b] = a
        size[a] += size[b]


for (a, b), value in edges.items():
    if value == 1:
        merge(a, b)

changed = True

while changed:
    changed = False

    for p in points:
        active = 0
        unknown = []

        for direction, edge in neighbours[p]:
            if edges[edge] == 1:
                active += 1

            elif edges[edge] == -1:
                unknown.append(edge)

        for edge in unknown:
            if active == 2:
                edges[edge] = 0
                changed = True

            elif active + len(unknown) == 2:
                edges[edge] = 1
                merge(*edge)
                changed = True

    for (a, b), value in edges.items():
        if value == -1:
            if root(a) == root(b):
                if size[root(a)] < len(points):
                    edges[a, b] = 0
                    changed = True

result = 0

for x, y in points:
    active = set()

    for direction, edge in neighbours[x, y]:
        if edges[edge] == 1:
            active.add(direction)

    for symbol in connections:
        if active == set(connections[symbol]):
            board[y][x] = symbol
            result += times[symbol] * (1 + y + 1000 * x)
            break

print("Part Two:", result)