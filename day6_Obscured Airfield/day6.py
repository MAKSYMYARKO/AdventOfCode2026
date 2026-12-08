from collections import deque
#part1
with open("day6_part1.txt", "r") as file:
    lines = file.read().splitlines()


connections = { }

for line in lines:
    a, b = line.split("-")
    a = int(a)

    for i in b.split(","):
        i = int(i)

        if a not in connections:
            connections[a] = set()

        if i not in connections:
            connections[i] = set()


        connections[a].add(i)
        connections[i].add(a)

queue = deque()
distance = {}

for i in  connections:
    if(len(connections[i]) == 2):
        queue.append(i)
        distance[i] = 0

while queue:
    current = queue.popleft()

    for i in connections[current]:
        if i not in distance:
            distance[i] = distance[current] + 1
            queue.append(i)

result = max(distance, key=distance.get)

print(result)

#part2


with open("day6_part2.txt", "r") as file:
    lines = file.read().splitlines()

connections = {}

for line in lines:
    a, b = line.split("-")
    a = int(a)

    for i in b.split(","):
        i = int(i)

        if a not in connections:
            connections[a] = set()

        if i not in connections:
            connections[i] = set()

        connections[a].add(i)
        connections[i].add(a)


def bfs(start):
    queue = deque([start])
    distance = {start: 0}

    while queue:
        current = queue.popleft()

        for i in connections[current]:
            if i not in distance:
                distance[i] = distance[current] + 1
                queue.append(i)

    return distance


corners = []

for i in connections:
    if len(connections[i]) == 2:
        corners.append(i)

distance1 = bfs(corners[0])

size = int(len(connections) ** 0.5) - 1

for i in corners:
    if distance1[i] == size:
        distance2 = bfs(i)
        break

positions = {}

for i in connections:
    x = (distance1[i] - distance2[i] + size) // 2
    y = distance1[i] - x

    positions[i] = (x, y)


def possible_positions(light):
    x, y = positions[light]

    x -= positions[1][0]
    y -= positions[1][1]

    return [
        (47 + x, 30 + y),
        (47 + x, 30 - y),
        (47 - x, 30 + y),
        (47 - x, 30 - y),
        (47 + y, 30 + x),
        (47 + y, 30 - x),
        (47 - y, 30 + x),
        (47 - y, 30 - x)
    ]


p2 = possible_positions(2)
p3 = possible_positions(3)
p2026 = possible_positions(2026)

for i in range(8):
    if p2[i] == (29, 59) and p3[i] == (56, 35):
        x, y = p2026[i]
        print(f"{x},{y}")
        break