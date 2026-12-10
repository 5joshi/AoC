from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def neighbors(region, c):
    return [nc for nc in region.get_neighbors(c, GRID_DELTA) if region[nc] != "#"]

def steps(region, robot): 
    expand = lambda c: [(1, nc) for nc in neighbors(region, c)]
    return a_star(robot, expand=expand, to_func=lambda c: region[c] == 'S')[0]

def solve1(d):
    return product(sum(steps(region, robot) for robot in region.findall('@')) for region in lmap(s_to_grid, d.split("\n\n")))

def broadcast_steps(region):
    s_dists = {}
    for s in region.findall("S"):
        s_dists |= bfs(s, expand=lambda c: neighbors(region, c))[0].items()

    def move(robots, dir):
        return tuple(nc if (nc := tadd(r, dir)) in region and region[nc] != "#" else r for r in robots)

    expand = lambda rs: [(1, move(rs, dir)) for dir in GRID_DELTA]
    heuristic = lambda rs: max(s_dists[r] for r in rs)
    to_func = lambda rs: all(region[r] == "S" for r in rs)
    return a_star(tuple(region.findall("@")), expand=expand, heuristic=heuristic, to_func=to_func)[0]

def solve2(d):
    return product(broadcast_steps(region) for region in lmap(s_to_grid, d.split("\n\n")))



s = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################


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