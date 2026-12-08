# Golfed the heck out of this one step for fun :) I cheated doing the algebra however - I put that into a solver :(
s, i, l = (t(x.split()[-1]) for t, x in zip((str, int, int), open("aoc2026/inputs/day8.txt")))
f=lambda p:s[p]if p<(l:=len(s))else f((i:=int((8*(p-l)+1)**0.5)-1>>1)*(i+5)//2+l-p)
for o in 0, 10**14:print("".join(map(f, range(i-1+o, i-1+o+l))))