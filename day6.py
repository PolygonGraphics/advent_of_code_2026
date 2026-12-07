import functools
import itertools

with open("aoc2026/inputs/day6.txt", "r") as f:
    lines = f.read().splitlines()

connections = {}

for line in lines:
    node, neighbors = line.split("-")
    neighbors = set(neighbors.split(","))
    if node not in connections:
        connections[node] = neighbors
    else:
        connections[node] = neighbors.union(connections[node])
    
    for neighbor in neighbors:
        if neighbor not in connections:
            connections[neighbor] = {node}
        else:
            connections[neighbor] = connections[neighbor].union({node})

corners = set()
edges = set()
general = set()

for node, conns in connections.items():
    match len(conns):
        case 4:
            general.add(node)
        case 3:
            edges.add(node)
        case 2:
            corners.add(node)
        case _:
            raise RuntimeError

all_nodes = corners.union(edges, general)

current_node = corners.pop()
visited_nodes = set()
line = []

# Getting first line
while True:
    line.append(current_node)
    visited_nodes.add(current_node)
    next_edges = connections[current_node].intersection(edges).difference(visited_nodes)
    if next_edges:
        current_node = next_edges.pop()
    else:
        next_corner = connections[current_node].intersection(corners).pop()
        visited_nodes.add(next_corner)
        line.append(next_corner)
        break

# Building all other lines
lines = [line]
while True:
    previous_line = line
    line = []
    done = False
    for node in previous_line:
        next_nodes = connections[node].difference(visited_nodes)
        if len(next_nodes) != 1:
            print(len(next_nodes))
            done = True
            break
        next_node = next_nodes.pop()
        line.append(next_node)
        visited_nodes.add(next_node)
    if done:
        break
    lines.append(line)

width = len(lines[0])
height = len(lines)

print("Part 1:", lines[height//2][width//2])

def get_coords(grid, id):
    for x in range(width):
        for y in range(height):
            if grid[y][x] == id:
                return x, y

actual_locations = [get_coords(lines, str(x)) for x in range(1, 4)]

needed_locations = [(47, 30), (29, 59), (56, 35)]

def get_differences(actual, needed):
    return [(y[0]-x[0], y[1]-x[1]) for x, y in zip(actual, needed)]

def identity(coords):
    return coords
def flip_x(coords):
    return (-coords[0], coords[1])
def flip_y(coords):
    return (coords[0], -coords[1])
def rotate_cw(coords):
    return (-coords[1], coords[0])
def offset(coords, offset_coords):
    return (coords[0]+offset_coords[0], coords[1]+offset_coords[1])

def compose(funcs):
    return lambda x: functools.reduce(lambda acc, f: f(acc), funcs, x)

functions = [flip_y, flip_x, rotate_cw]

def find_transformation_function(actual, needed, funcs):
    for i in range(len(funcs)+1):
        for combination in itertools.permutations(funcs, i):
            if not combination:
                combined_function = lambda x: x
            else:
                combined_function = compose(combination)
            new_differences = get_differences([combined_function(x) for x in actual], needed)
            if all(x == new_differences[0] for x in new_differences):
                offset_coords = new_differences[0]
                return lambda x: offset(combined_function(x), offset_coords)

print("Part 2:", find_transformation_function(actual_locations, needed_locations, functions)(get_coords(lines, "2026")))
