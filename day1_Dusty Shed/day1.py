with open("day1_part1.txt", "r") as file:
    numbers = file.read().split()

    how_much = {}

    for i in numbers:
        i = int(i)

        if i in how_much:
            how_much[i] += 1
        else:
            how_much[i] = 1


result = sorted(how_much, key=how_much.get)

result = result[0] * result[1] * result[2]

print(result)