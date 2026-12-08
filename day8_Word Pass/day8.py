#part1

with open("day8_part1.txt", "r") as file:
    lines = file.read().splitlines()

seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])

n = 1

while len(seed) < start + length - 1:
    letters = seed[n - 1:2 * n - 1]
    seed += letters[::-1]
    n += 1

password = seed[start - 1:start - 1 + length]

print(password)

#part2

from math import isqrt

with open("day8_part2.txt", "r") as file:
    lines = file.read().splitlines()

seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])

start += 100000000000000


def find_letter(position):
    while position >= len(seed):
        k = position - len(seed)

        n = (isqrt(8 * k + 1) + 1) // 2

        previous_length = len(seed) + n * (n - 1) // 2

        offset = position - previous_length

        position = 2 * n - 2 - offset

    return seed[position]


password = ""

for i in range(length):
    password += find_letter(start - 1 + i)

print(password)