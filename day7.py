from collections import defaultdict

import sympy as sp  # type: ignore

dataset = defaultdict(set)
x_equations = []
y_equations = []
all_symbols = set()

with open("aoc2026/inputs/day7.txt", "r") as f:
    for line in f:
        line = line.strip()
        at, info = line.split(" ", maxsplit=1)
        at_symbol = sp.Symbol(at, integer=True, positive=True, real=True)
        all_symbols.add(at_symbol)
        data = {}
        if "at" in info:
            coords_str = tuple(info.split(" ")[-1].split(","))
            coords = tuple(int(x) for x in coords_str)
            x_equations.append(sp.Eq(at_symbol, coords[0]))
            y_equations.append(sp.Eq(at_symbol, coords[1]))
            data = (None, None, coords)
            
        if "from" in info:
            split_info = info.split(" ")
            offset_coords = tuple(int(x) for x in split_info[1].split(","))
            from_symbol = sp.Symbol(split_info[-1], integer=True, positive=True, real=True)
            all_symbols.add(from_symbol)
            x_equations.append(sp.Eq(at_symbol, from_symbol + offset_coords[0]))
            y_equations.append(sp.Eq(at_symbol, from_symbol + offset_coords[1]))
            data = (split_info[-1], None, offset_coords)
            
        if "between" in info:
            command = "between"
            split_info = info.split(" ")
            a_symbol = sp.Symbol(split_info[-1], integer=True, positive=True, real=True)
            all_symbols.add(a_symbol)
            b_symbol = sp.Symbol(split_info[-3], integer=True, positive=True, real=True)
            all_symbols.add(b_symbol)
            x_equations.append(sp.Eq(2*at_symbol, a_symbol + b_symbol))
            y_equations.append(sp.Eq(2*at_symbol, a_symbol + b_symbol))
            data = (split_info[-3], split_info[-1], None)
        dataset[at].add(data)

symbol_list = list(all_symbols)
x_index = symbol_list.index(sp.Symbol("X", integer=True, positive=True, real=True))
shovel_index = symbol_list.index(sp.Symbol("SHOVEL", integer=True, positive=True, real=True))

solution_x = next(iter(sp.linsolve(x_equations, symbol_list)))
solution_y = next(iter(sp.linsolve(y_equations, symbol_list)))

print(f"Part 1: {solution_x[shovel_index]},{solution_y[shovel_index]}")
print(f"Part 2: {solution_x[x_index]},{solution_y[x_index]}")