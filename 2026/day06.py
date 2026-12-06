from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def parse(d):
    lines = lmap(positive_ints, d.splitlines())
    conns = defaultdict(set)  
    for n0, *nums in lines:
        conns[n0] |= {*nums}
        for num in nums:
            conns[num] |= {n0}

    return conns

def solve1(d):
    conns = parse(d)
    corners = [n for n in conns if len(conns[n]) == 2]
    d0, d1, d2 = [bfs(corners[i], lambda c: conns[c])[0].items() for i in range(3)]
    return (d0 & d1 & d2).pop()[0]

def solve2(d, anchors={1: (47, 30), 2: (29, 59), 3: (56, 35)}, target=2026):
    conns = parse(d)
    corners = [n for n in conns if len(conns[n]) == 2]
    d0, _ = bfs(corners[0], lambda c: conns[c])
    size = max(d0.values()) // 2 + 1
    d1, _ = bfs(next(c for c in corners if d0[c] == size - 1), lambda c: conns[c])
    coords = {n: ((d0[n] + d1[n] - size + 1) // 2, (d0[n] - d1[n] + size - 1) // 2) for n in conns}

    for mr, mc, swap in it.product([1, -1], [1, -1], [True, False]):
        rotate = lambda r, c: (mr * r, mc * c) if not swap else (mr * c, mc * r)
        shift = tsub(anchors[1], rotate(*coords[1]))
        transform = lambda n: tadd(rotate(*coords[n]), shift)
        if all(transform(n) == c for n, c in anchors.items()):
            return ",".join(map(str, transform(target)))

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
    if e2 and s != "": print("Example Solution:", solve2(s, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7))
    if ex2: print("Example 2 Solution:", solve2(s2))
    if r2: print("Actual Solution:", sol2 := solve2(inp))
    
    if (one and r1) or (two and r2):
        go = input('Submit? [y/N] ')
        if go == 'y':
            if one and r1: submit(sol1, part=1, year=YEAR, day=DAY)
            if two and r2: submit(sol2, part=2, year=YEAR, day=DAY)