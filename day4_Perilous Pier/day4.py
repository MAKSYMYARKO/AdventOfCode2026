#part1
with open("day4_part1.txt", "r") as file:
    barcodes = file.read().splitlines()

result = 0

for barcode in barcodes:
    for size in range(1,len(barcode) + 1):
        patern = ["?"] * size
        correct = True

        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue

            position = i % size


            if patern[position] == "?":
                patern[position] = barcode[i]

            elif patern[position] != barcode[i]:
                correct = False
                break

        if correct:
            result += size
            break

print(result)

#part2

with open("day4_part2.txt", "r") as file:
    barcode = "".join(file.read().split())

for size in range(1, len(barcode) + 1):
    pattern = ["?"] * size
    correct = True

    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue

        position = i % size

        if pattern[position] == "?":
            pattern[position] = barcode[i]

        elif pattern[position] != barcode[i]:
            correct = False
            break

    if correct:
        print(size)
        break
