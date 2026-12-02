from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

ORDER = "roygbv"

def solve1(d):
    instructions = list(d)
    result = 0
    curr_idx = 0

    for instr in instructions:
        if ORDER.index(instr) <= curr_idx:
            result += 6
        result += ORDER.index(instr) - curr_idx
        curr_idx = ORDER.index(instr)
    return result

def solve2(d):
    instructions = list(d)
    new_instructions = ""
    for c in "rvbgyo":
        new_instructions += c * instructions.count(c) 
    return solve1(new_instructions)

s = """
roygbv
""".strip()
s2 = """
vrvbvg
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