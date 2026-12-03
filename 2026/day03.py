from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def solve1(d):
    grid = s_to_grid(d)
    result = 0
    
    for r in range(grid.nrows):
        for c in range(grid.ncols):
            areas = min(grid.nrows - r - 1, grid.ncols - c - 1)
            if areas <= 0: continue
            for area in range(1, areas+1):
                
                if grid[(r, c)] == grid[(r + area, c)] == grid[(r + area, c+area)] == grid[(r, c+area)] == "#":
                    print(r, c, area)
                    result +=1
    
    return result

def solve2(d):
    grid = s_to_grid(d)
    result = 0
    
    for r in range(grid.nrows):
        for c in range(grid.ncols):
            areas = min(grid.nrows - r - 1, grid.ncols - c - 1)
            if areas <= 0: continue
            for area in range(1, areas+1):
                square = [(r, c), (r, c + area), (r + area, c), (r+area, c+area)]
                if area >= 2:
                    for rows in range(1, area):
                        diagonal = [(r, c+rows), (r + rows, c + area), (r + area - rows, c), (r+area , c - rows +area)]
                        try:
                            if all(map(lambda x: grid[x] == "#", diagonal)):
                                print(r, c, area)
                                result +=1
                        except:
                            pass

                if all(map(lambda x: grid[x] == "#", square)):
                    print(r, c, area)
                    result +=1
                
    
    return result



s = """
#######
#######
#######
#######
#######
#######
#######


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