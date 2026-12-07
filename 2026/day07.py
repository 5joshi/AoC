from utils import *
import z3

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def solve1(d):
    lines = lmap(words_and_ints, d.splitlines())
    coords = {}
    while "SHOVEL" not in coords.keys():
        for line in lines:
            if line[0] in coords: continue
            if "at" in line:
                coords[line[0]] = (line[-2], line[-1])
            elif "from" in line and line[-1] in coords:
                coords[line[0]] = tadd(coords[line[-1]], (line[2], line[3]))
            elif line[-1] in coords and line[-3] in coords:
                coords[line[0]] = tdiv(tadd(coords[line[-3]], coords[line[-1]]), 2)
    return f"{int(coords["SHOVEL"][0])},{int(coords["SHOVEL"][1])}"

def solve2(d):
    lines = lmap(words_and_ints, d.splitlines())
    vars = {line[0] for line in lines} | {line[-1] for line in lines} | {line[-3] for line in lines if "and" in line}
    vars = {var: (z3.Real(f'{var}_x'), z3.Real(f'{var}_y')) for var in vars}

    solver = z3.Solver()
    for l in lines:
        if "at" in l:
            x, y = vars[l[0]]
            solver.add(x == l[-2], y == l[-1])
        elif "from" in l:
            x1, y1 = vars[l[0]]
            x2, y2 = vars[l[-1]]
            solver.add(x1 - l[2] == x2, y1 - l[3] == y2)
        else:
            x1, y1 = vars[l[0]]
            x2, y2 = vars[l[-3]]
            x3, y3 = vars[l[-1]]
            solver.add(2 * x1 == (x2 + x3), 2 * y1 == (y2 + y3))

    if solver.check() != z3.sat: return "No solution found"
    m = solver.model()
    x, y = vars["X"]
    return f"{m[x]},{m[y]}"

s = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip()
s2 = """

""".strip()

if __name__ == '__main__':
    one, two, e1, e2, ex1, ex2, r1, r2 = get_solution_booleans(sys.argv)
            
    if e1 or ex1 or r1: print("PART 1")
    if e1 and s != "": print("Example Solution:", solve1(s))
    if ex1: print("Example 2 Solution:", solve1(s2))
    if r1: print("Actual Solution:", sol1 := solve1(inp))

    if e2 or ex2 or r2: print("PART 2")
    # if e2 and s != "": print("Example Solution:", solve2(s))
    if ex2: print("Example 2 Solution:", solve2(s2))
    if r2: print("Actual Solution:", sol2 := solve2(inp))
    
    if (one and r1) or (two and r2):
        go = input('Submit? [y/N] ')
        if go == 'y':
            if one and r1: submit(sol1, part=1, year=YEAR, day=DAY)
            if two and r2: submit(sol2, part=2, year=YEAR, day=DAY)