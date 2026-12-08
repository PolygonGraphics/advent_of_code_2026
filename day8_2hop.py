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

def generate_next_extension(current_string, index, start_len):
    # Python allows string slicing past the end of the string without warning, we do not want that.
    assert index*2 < len(current_string)

    # The none bit is a quirk of Python that the end index is exclusive. If you are slicing the array backwards and want index 0 included
    # you would have to input -1. That is however defined as the end of the string... => You need to input None.
    extension = current_string[index*2:(index-1 if index >= 1 else None):-1]

    # This step generates this range of indicies:
    lower_bound = start_len + (index*(index+1))//2
    upper_bound = lower_bound + index
    return extension, lower_bound, upper_bound

def get_password(seed, start_index, length):
    seed = bytearray(seed, "ascii")

    # Insight: 
    # The growth rate of the growth rate of the string is linear, thus the growth rate of the string is quadratic,
    # in fact the explicit formula is Gaussians sum formula for the triangle numbers (n(n+1))/2 plus our starting length.
    # To get the index that starts to generate the correct bit of string we reverse our formula for the length of the string at an index, which comes out to 
    # (sqrt(8*start_index - 8*start_length + 1) - 1) / 2
    # To generate all of the code that the second bit needs for its generation, we just need to generate 2 times the max index we will access
    # Which gets us to O(sqrt(starting_length)), and makes our output computable.

    start_length = len(seed)
    index = 0
    while len(seed) <= math.isqrt(8*(start_index+length) - 8*start_length + 1):
        extension, lower_bound, upper_bound = generate_next_extension(seed, index, start_length)
        seed += extension
        index += 1

    index = (math.isqrt(8*start_index - 8*start_length + 1) - 1) // 2

    target_region = bytearray("", "ascii")
    upper_bound = 0
    lower_bound = None
    while upper_bound < start_index+length-1:
        extension, next_lower_bound, upper_bound = generate_next_extension(seed, index, start_length)
        if lower_bound is None:
            lower_bound = next_lower_bound
        target_region += extension
        index += 1

    start_slice = start_index - lower_bound
    return target_region[start_slice:start_slice+length].decode("ascii")

print("Part 1:", get_password(seed, start_index, length))

start_index += 100_000_000_000_000

print("Part 2:", get_password(seed, start_index, length))