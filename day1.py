with open("aoc2026/inputs/day1.txt", "r") as f:
    data = f.read()
    data = data.splitlines()

counter = {}
for id in data:
    if id in counter:
        counter[id] += 1
    else:
        counter[id] = 1
counter_list = list(counter.items())
counter_list.sort(key=lambda x: -x[1])
answers = [int(x[0]) for x in counter_list[:3]]
answer = 1
for x in answers:
    answer = answer * x
print("Part 1:", answer)

answers = [int(x[0]) for x in counter_list[-3:]]
answer = 1
for x in answers:
    answer = answer * x
print("Part 2:", answer)