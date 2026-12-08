#part1
with open("day5_part1.txt", "r") as file:
    buttons = file.read().split()

buttons = [i.strip("[]") for i in buttons]


def press(number, button):
    if button == "oct":
        return int(oct(number)[2:])

    elif button == "bksp":
        return number // 10

    elif button.startswith("*"):
        return number * int(button[1:])

    elif button.startswith("/"):
        return number // int(button[1:])

    elif "->" in button:
        a, b = button.split("->")
        return int(str(number).replace(a, b))

    else:
        return int(str(number) + button)


numbers = {0}

for i in range(3):
    new_numbers = set()

    for number in numbers:
        for button in buttons:
            new_numbers.add(press(number, button))

    numbers.update(new_numbers)

print(sum(numbers))

#part2
with open("day5_part2.txt", "r") as file:
    buttons = file.read().split()

buttons = [i.strip("[]") for i in buttons]


def press(number, button):
    if button == "oct":
        return int(oct(number)[2:])

    elif button == "bksp":
        return number // 10

    elif button.startswith("*"):
        return number * int(button[1:])

    elif button.startswith("/"):
        return number // int(button[1:])

    elif "->" in button:
        a, b = button.split("->")
        return int(str(number).replace(a, b))

    else:
        return int(str(number) + button)


numbers = {0}
queue = [0]

while queue:
    number = queue.pop()

    for button in buttons:
        new_number = press(number, button)

        if new_number <= 9999 and new_number not in numbers:
            numbers.add(new_number)
            queue.append(new_number)

print(sum(numbers))