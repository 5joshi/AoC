from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def step(curr, op):
    if m := re.fullmatch(r"\[(\d+)\]", op):       
        return int(str(curr) + m[1])
    if m := re.fullmatch(r"\[\*(\d+)\]", op):   
        return curr * int(m[1])
    if m := re.fullmatch(r"\[/(\d+)\]", op):     
        return curr // int(m[1])
    if m := re.fullmatch(r"\[(\d+)->(\d+)\]", op): 
        return int(str(curr).replace(m[1], m[2]))
    if op == "[oct]":
        return int(f"{curr:o}")
    if op == "[bksp]":
        return curr // 10

def possible(d):
    expand = lambda curr: [n for op in d.split() if (n := step(curr, op)) <= 9999]
    return bfs(0, expand)[0]

def solve1(d):
    return sum(k for k, v in possible(d).items() if v <= 3)

def solve2(d):
    return sum(possible(d))


s = """
[9] [*9] [/2] [1->9] [oct] [bksp]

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