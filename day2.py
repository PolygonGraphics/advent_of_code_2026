positions = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def calculate_distance(positions, program):
    old_pos = 0
    total = 0
    for char in program:
        if char not in positions:
            continue
        new_pos = positions[char]
        total += (new_pos - old_pos - 1)%6 + 1
        old_pos = new_pos
    return total

def sort_program(positions, program):
    return sorted(program, key=lambda x: -6 if positions[x] == 0 else -positions[x])

with open("aoc2026/inputs/day2.txt", "r") as f:
    in_data = f.read()
    in_data = in_data.strip()

print("Part 1:", calculate_distance(positions, in_data))
print("Part 2:", calculate_distance(positions, sort_program(positions, in_data)))
