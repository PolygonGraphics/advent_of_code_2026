import math

parameters = {}
with open("aoc2026/inputs/day8.txt", "r") as f:
    for line in f:
        key, value = line.split(":")
        key = key.strip().lower()
        value = value.strip()
        match key:
            case "seed":
                seed = value
            case "password start":
                start_index = int(value) - 1
            case "password length":
                length = int(value)

def get_char_at(seed, pos):
    if pos < len(seed):
        return seed[pos]

    # If we are not in the seed, we need to figure out what iteration of the algorithm generated the bit we were in
    index = (math.isqrt(8*pos - 8*len(seed) + 1) - 1) // 2
    # The upper bound of the generation got accessed at the lower bound of the access
    lower_bound = len(seed) + (index*(index+1))//2
    new_pos = 2*index - (pos-lower_bound)
    return get_char_at(seed, new_pos)

def get_password(seed, start_index, length):
    return "".join(get_char_at(seed, pos) for pos in range(start_index, start_index+length))
    

print("Part 1:", get_password(seed, start_index, length))

start_index += 100_000_000_000_000

print("Part 2:", get_password(seed, start_index, length))