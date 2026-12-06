from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def solve1(d):
    lines = d.splitlines()
    conns = defaultdict(set)
    result = 0
    
    for line in lines:
        line = positive_ints(line)
        for num in line[1:]:
            conns[line[0]].add(num)
            conns[num].add(line[0])

    expand = lambda start: conns[start]

    min_dist = math.inf
    best_node = None
    for k in conns:
        dists, _ = bfs(k, expand)
        if (m := max(dists.values())) < min_dist:
            min_dist = m
            best_node = k
    
    return best_node

def solve2(d):
    lines = d.splitlines()
    conns = defaultdict(set)
    result = 0
    
    for line in lines:
        line = positive_ints(line)
        for num in line[1:]:
            conns[line[0]].add(num)
            conns[num].add(line[0])

    expand = lambda start: conns[start]
    corners = [n for n in conns if len(conns[n]) == 2]
    d0, _ = bfs(corners[0], expand)
    size = max(d0.values()) // 2 + 1
    d1, _ = bfs(next(k for k in corners if d0[k] == size - 1), expand)
    coords = {n: ((d0[n] + d1[n] - size + 1) // 2, (d0[n] - d1[n] + size - 1) // 2) for n in conns}


    def check(coords):
        shift = tsub((47, 30), coords[1])
        coords = {n: tadd(coords[n], shift) for n in coords}
        if coords[2] == (29, 59) and coords[3] == (56, 35):
            return coords[2026]
        return None

    for rm, cm in it.product([1, -1], repeat=2):
        if (result := check({n: (r * rm, c * cm) for n, (r, c) in coords.items()})) is not None:
            return result
        if (result := check({n: (c * rm, r * cm) for n, (r, c) in coords.items()})) is not None:
            return result

s = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3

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