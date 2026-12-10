from collections import deque
from heapq import heappush, heappop

directions = {
    "up": (0, -1),
    "down": (0, 1),
    "left": (-1, 0),
    "right": (1, 0)
}


# part1

with open("day10_part1.txt", "r") as f:
    regions = f.read().strip().split("\n\n")


def bfs(board, start):
    queue = deque()
    visited = set()

    queue.append((start[0], start[1], 0))
    visited.add(start)

    while queue:
        x, y, distance = queue.popleft()

        if board[y][x] == "S":
            return distance

        for direction in directions:
            dx, dy = directions[direction]

            nx = x + dx
            ny = y + dy

            if nx < 0 or ny < 0 or nx >= len(board[0]) or ny >= len(board):
                continue

            if board[ny][nx] == "#":
                continue

            if (nx, ny) in visited:
                continue

            visited.add((nx, ny))
            queue.append((nx, ny, distance + 1))

    return None


result = 1

for region in regions:
    board = region.splitlines()

    robots = []

    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] == "@":
                robots.append((x, y))

    total = 0

    for robot in robots:
        distance = bfs(board, robot)
        total += distance

    result *= total

print("Part One:", result)


# part2

with open("day10_part2.txt", "r") as f:
    regions = f.read().strip().split("\n\n")


def move_robots(board, state, direction):
    new_state = []

    dx, dy = directions[direction]

    for x, y in state:
        nx = x + dx
        ny = y + dy

        if nx < 0 or ny < 0 or nx >= len(board[0]) or ny >= len(board):
            new_state.append((x, y))

        elif board[ny][nx] == "#":
            new_state.append((x, y))

        else:
            new_state.append((nx, ny))

    return tuple(new_state)


def check_shelters(board, state):
    for x, y in state:
        if board[y][x] != "S":
            return False

    return True


def get_distances(board):
    queue = deque()
    distances = {}

    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] == "S":
                queue.append((x, y))
                distances[(x, y)] = 0

    while queue:
        x, y = queue.popleft()

        for direction in directions:
            dx, dy = directions[direction]

            nx = x + dx
            ny = y + dy

            if nx < 0 or ny < 0 or nx >= len(board[0]) or ny >= len(board):
                continue

            if board[ny][nx] == "#":
                continue

            if (nx, ny) in distances:
                continue

            distances[(nx, ny)] = distances[(x, y)] + 1
            queue.append((nx, ny))

    return distances


def heuristic(state, distances):
    maximum = 0

    for robot in state:
        if distances[robot] > maximum:
            maximum = distances[robot]

    return maximum


def astar(board, robots):
    distances = get_distances(board)

    for robot in robots:
        if robot not in distances:
            print("Robot", robot, "nie ma drogi do schronienia")
            return None

    queue = []
    visited = {}

    start = tuple(robots)

    heappush(queue, (heuristic(start, distances), 0, start))
    visited[start] = 0

    while queue:
        priority, negative_distance, state = heappop(queue)

        distance = -negative_distance

        if visited[state] != distance:
            continue

        if check_shelters(board, state):
            return distance

        for direction in directions:
            new_state = move_robots(board, state, direction)

            new_distance = distance + 1

            if new_state in visited:
                if visited[new_state] <= new_distance:
                    continue

            visited[new_state] = new_distance

            priority = new_distance + heuristic(new_state, distances)

            heappush(queue, (priority, -new_distance, new_state))

    return None


result = 1

for i, region in enumerate(regions, start=1):
    if not region.strip():
        continue

    board = region.strip().splitlines()

    robots = []

    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] == "@":
                robots.append((x, y))

    print("\nRozpoczynam region:", i)
    print("Liczba robotów:", len(robots))
    print("Rozmiar mapy:", len(board[0]), "x", len(board))

    if not robots:
        print("Brak robotów w regionie")
        break

    distance = astar(board, robots)

    if distance is None:
        print("Nie znaleziono rozwiązania")
        break

    print("Liczba instrukcji:", distance)

    result *= distance

else:
    print("Part Two:", result)