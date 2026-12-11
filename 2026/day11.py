from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def solve1(d):
    global acc 
    acc = 2026
    for line in d.splitlines():
        if "if" in line: 
            line += " else acc"
        exec(line, globals())
    return acc

def merge(ranges):
    out = []
    for lo, hi in sorted(ranges):
        if lo > hi: continue
        if out and lo <= out[-1][1] + 1: out[-1] = (out[-1][0], max(out[-1][1], hi))
        else: out.append((lo, hi))
    return out

def solve2(d):
    ranges = [(2026, 2026)]
    for line in d.splitlines()[::-1]:
        x, *y = ints(line)
        new_ranges = []
        for lo, hi in ranges:
            a, b = (lo - x, hi - x) if '+' in line else (x - hi, x - lo)
            if not y: new_ranges.append((a, b))
            elif '<' in line: new_ranges += [(a, min(b, y[0] - 1)), (max(lo, y[0]), hi)]
            else: new_ranges += [(max(a, y[0] + 1), b), (lo, min(hi, y[0]))]
        ranges = merge(new_ranges)

    return sum(hi - lo + 1 for lo, hi in ranges)


s = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359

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
    if e2 and s != "": print("Example Solution:", solve2(s))
    if ex2: print("Example 2 Solution:", solve2(s2))
    if r2: print("Actual Solution:", sol2 := solve2(inp))
    
    if (one and r1) or (two and r2):
        go = input('Submit? [y/N] ')
        if go == 'y':
            if one and r1: submit(sol1, part=1, year=YEAR, day=DAY)
            if two and r2: submit(sol2, part=2, year=YEAR, day=DAY)