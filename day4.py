with open("aoc2026/inputs/day4.txt", "r") as f:
    lines = f.read().splitlines()
def process_code(code):
    for length in range(1, len(code) + 1):
        if all(len(set(code[i::length]) - {"?"}) <= 1 for i in range(length)):
            return length
print("Part 1:", sum(map(process_code, lines)))
print("Part 2:", process_code("".join(lines)))