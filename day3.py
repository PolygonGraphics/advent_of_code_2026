def count_squares(input, rotated=False):
    n_chars_in_line = len(input[0])
    n_lines = len(input)
    max_width = min(n_lines, n_chars_in_line)
    counter = 0
    for size in range(1, max_width+1):
        for step_over in range(size if rotated else 1):
            for line in range(n_lines-size):
                for char in range(n_chars_in_line-size):
                    # Top left
                    if input[line][char+step_over] != "#":
                        continue
                    # Top right
                    if input[line+step_over][char+size] != "#":
                        continue
                    # Bottom left
                    if input[line+size-step_over][char] != "#":
                        continue
                    # Bottom right
                    if input[line+size][char+size-step_over] != "#":
                        continue
                    counter += 1
    return counter

with open("aoc2026/inputs/day3.txt", "r") as f:
    lines = f.readlines()
lines = [line.strip() for line in lines]

print("Part 1:", count_squares(lines))

print("Part 2:", count_squares(lines, rotated=True))