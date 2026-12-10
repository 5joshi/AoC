from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def look(region, robot): 
    neighbors = lambda x: [(1, n) for n in region.get_neighbors(x, GRID_DELTA) if region[n] != "#"]
    return a_star(robot, expand=neighbors, to_func=lambda c: region[c] == 'S')[0]

def solve1(d):
    regions = lmap(lambda r: s_to_grid(r),d.split("\n\n"))
    print(regions[0])
    result = 1
    
    for i, region in enumerate(regions):
        result *= sum(look(region, robot) for robot in region.findall('@'))
    
    return result

def solve2(d):
    regions = lmap(lambda r: s_to_grid(r),d.split("\n\n"))
    print(regions[0])
    result = 1
    
    for i, region in enumerate(regions):
        robots = tuple(region.findall("@"))
        def neighbors(curr):
            moves = []
            # for j, robot in enumerate(curr):
            #     for nc in region.get_neighbors(robot, GRID_DELTA):
            #         if region[nc] != "#":
            #             tmp = [*curr]
            #             tmp[j] = nc
            #             moves.append(tmp)
            for dir in GRID_DELTA:
                tmp = [*curr]
                for j, robot in enumerate(curr):
                    if (nc := tadd(robot, dir)) in region and region[nc] != "#":
                        tmp[j] = nc
                moves.append(tmp)
            return [(1, tuple(elem)) for elem in moves]


        to_shelter = {}
        for shelter in region.findall("S"):
            dists, _ = bfs(shelter, expand=lambda c: [n for n in region.get_neighbors(c, GRID_DELTA) if region[n] != "#"])
            for c, dist in dists.items(): to_shelter[c] = min(dist, to_shelter.get(c, dist))

        def heuristic(robots):
            return max(to_shelter[robot] for robot in robots)
        
        dist, path = a_star(robots, expand=neighbors, to_func=lambda c: all(region[elem] == "S" for elem in c), heuristic=heuristic)
        # print(dist, path)
        result *= dist
    
    return result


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