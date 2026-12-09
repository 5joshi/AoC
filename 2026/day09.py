from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

CONNECTIONS = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
POINTS_AT_ME = {'U': '|F7', 'D': '|JL', 'L': '-FL', 'R': '-J7'}
BASE = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def solve1(d):
    grid = s_to_grid(d)
    change = True
    while change:
        change = False
        dots = grid.findall('.')
        for c in dots:
            forced, possible = set(), set()
            for dir in GRID_DELTA:
                if (nc := tadd(c, dir)) not in grid: continue
                k = DELTA_TO_UDLR[dir]
                if grid[nc] in POINTS_AT_ME[k]: forced.add(k)
                elif grid[nc] == '.': possible.add(k)
            if len(forced | possible) == 2: forced |= possible
            elif len(forced) != 2: continue
            grid[c] = next(s for s, v in CONNECTIONS.items() if set(v) == forced)
            change = True

    return sum(BASE[grid[(r, c)]] * ((r + 1) + (c * 1000)) for (r, c) in grid.findall_func(lambda x: x in CONNECTIONS))


def solve2(d):
    grid = s_to_grid(d)
    uf = UnionFind(grid.nrows * grid.ncols)
    c_to_int = lambda c: c[0] * grid.ncols + c[1]
    join = lambda a, b: uf.merge(c_to_int(a), c_to_int(b))
    in_same_set = lambda a, b: uf.find(c_to_int(a)) == uf.find(c_to_int(b))
    for c in grid.findall_func(lambda x: x in CONNECTIONS):
        for k in CONNECTIONS[grid[c]]: join(c, tadd(c, CHAR_TO_DELTA[k]))

    change = True
    while change:
        change = False
        dots = grid.findall('.')
        for c in dots:
            forced, possible = set(), set()
            for dir in GRID_DELTA:
                if (nc := tadd(c, dir)) not in grid: continue
                k = DELTA_TO_UDLR[dir]
                if grid[nc] in POINTS_AT_ME[k]: forced.add(k)
                elif grid[nc] == '.' and (not in_same_set(c, nc) or len(dots) == 2): possible.add(k)
            if len(forced | possible) == 2: forced |= possible
            elif len(forced) != 2: continue
            grid[c] = next(s for s, v in CONNECTIONS.items() if set(v) == forced)
            for k in forced: join(c, tadd(c, CHAR_TO_DELTA[k]))
            change = True

    return sum(BASE[grid[(r, c)]] * ((r + 1) + (c * 1000)) for (r, c) in grid.findall_func(lambda x: x in CONNECTIONS))

    


s = """
...#..
......
F...F.
L..7..
......
...#..

""".strip()
s2 = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........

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