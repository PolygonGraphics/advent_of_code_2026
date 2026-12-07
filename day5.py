with open("aoc2026/inputs/day5.txt", "r") as f:
    buttons = f.read().strip().split(" ")

def octal(number):
    return int(oct(number)[2:])

def bksp(number):
    string = str(number)[:-1]
    if string == "":
        return 0
    return int(string)

def replace(number, old, new):
    return int(str(number).replace(old, new))

def press_da_buton(number, button):
    if "oct" in button:
        return octal(number)
    if "bksp" in button:
        return bksp(number)
    if "->" in button:
        old = button[1]
        new = button[4]
        return int(replace(number, old, new))
    if "*" in button:
        return number * int(button[2])
    if "/" in button:
            return number // int(button[2])
    new_number = button[1]
    if number == 0:
        return int(new_number)
    return int(str(number) + str(new_number))


working_set = {0}
for i in range(3):
    curr_set = working_set.copy()
    for number in curr_set:
        for button in buttons:
            working_set.add(press_da_buton(number, button))

print("Part 1:", sum(working_set))

working_set = {0}
while True:
    curr_set = working_set.copy()
    for number in curr_set:
        for button in buttons:
            new_number = press_da_buton(number, button)
            if len(str(new_number)) <= 4:
                working_set.add(new_number)
    if curr_set == working_set:
        break

print("Part 2:", sum(working_set))