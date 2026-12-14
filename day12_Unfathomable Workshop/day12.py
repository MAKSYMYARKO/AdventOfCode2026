from collections import defaultdict
from heapq import heappush, heappop

recursive = {}
mundane = {}

with open("day12_part1.txt", "r") as file:
    blocks = file.read().split('Room "')

    for block in blocks[1:]:
        name = block[0]
        rows = []

        for line in block.splitlines()[1:]:
            if line.strip() and line.strip() != "```":
                rows.append(line.strip())

        size = len(rows[0])

        recursive[name] = rows[:size]
        mundane[name] = rows[size:2 * size]


def add_edge(graph, a, b, cost):
    graph[a].append((b, cost))
    graph[b].append((a, cost))


def dijkstra(graph, start):
    distances = {start: 0}
    queue = [(0, start)]

    while queue:
        distance, point = heappop(queue)

        if distance != distances[point]:
            continue

        for neighbour, cost in graph[point]:
            new_distance = distance + cost

            if new_distance < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_distance
                heappush(queue, (new_distance, neighbour))

    return distances


def compress(graph, size):
    doors = []

    for x, y in graph:
        if x == 0 or y == 0 or x == size - 1 or y == size - 1:
            doors.append((x, y))

    edges = []

    for i, a in enumerate(doors):
        distances = dijkstra(graph, a)

        for b in doors[i + 1:]:
            if b in distances:
                edges.append((a, b, distances[b]))

    return edges


def small_room(board):
    graph = defaultdict(list)
    size = len(board)

    for y in range(size):
        for x in range(size):
            if board[y][x] != ".":
                continue

            if x + 1 < size and board[y][x + 1] == ".":
                add_edge(graph, (x, y), (x + 1, y), 1)

            if y + 1 < size and board[y + 1][x] == ".":
                add_edge(graph, (x, y), (x, y + 1), 1)

    return compress(graph, size)


def expand(board, rooms, size):
    graph = defaultdict(list)

    for y, row in enumerate(board):
        for x, name in enumerate(row):

            for a, b, cost in rooms[name]:
                p = (a[0] + x * size, a[1] + y * size)
                q = (b[0] + x * size, b[1] + y * size)

                add_edge(graph, p, q, cost)

    for x, y in list(graph):

        if x % size == size - 1 and (x + 1, y) in graph:
            add_edge(graph, (x, y), (x + 1, y), 1)

        if y % size == size - 1 and (x, y + 1) in graph:
            add_edge(graph, (x, y), (x, y + 1), 1)

    return compress(graph, size * len(board))


rooms = {}

for name in mundane:
    rooms[name] = small_room(mundane[name])


size = len(mundane["T"])

for i in range(9):
    new_rooms = {}

    for name in recursive:
        new_rooms[name] = expand(recursive[name], rooms, size)

    rooms = new_rooms
    size *= len(recursive["T"])


possible = []

for a, b, cost in rooms["T"]:
    if {a[0], b[0]} == {0, size - 1}:
        possible.append(cost)

print("Part One:", min(possible))


