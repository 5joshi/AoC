from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def step(curr, op):
    if m := re.fullmatch(r"\[(\d+)\]", op):       
        curr = int(str(curr) + m[1])
    elif m := re.fullmatch(r"\[\*(\d+)\]", op):   
        curr *= int(m[1])
    elif m := re.fullmatch(r"\[/(\d+)\]", op):     
        curr //= int(m[1])
    elif m := re.fullmatch(r"\[(\d)->(\d)\]", op): 
        curr = int(str(curr).replace(m[1], m[2]))
    elif op == "[oct]":
        curr = int(f"{curr:o}")
    elif op == "[bksp]":
        curr //= 10
    return curr

def solve1(d):
    ops = d.split()
    result = set()

    for n in range(4):
        for curr_ops in it.product(ops, repeat=n):
            curr = 0
            for op in curr_ops:
                if m := re.fullmatch(r"\[(\d+)\]", op):       
                    curr = int(str(curr) + m[1])
                elif m := re.fullmatch(r"\[\*(\d+)\]", op):   
                    curr *= int(m[1])
                elif m := re.fullmatch(r"\[/(\d+)\]", op):     
                    curr //= int(m[1])
                elif m := re.fullmatch(r"\[(\d)->(\d)\]", op): 
                    curr = int(str(curr).replace(m[1], m[2]))
                elif op == "[oct]":
                    curr = int(f"{curr:o}")
                elif op == "[bksp]":
                    curr //= 10
            result |= {curr}
            print(result)

    
    return sum(result)

def solve2(d):
    ops = d.split()

    expand = lambda curr: [n for op in ops if (n := step(curr, op)) <= 9999]
    dists, _ = bfs(0, expand)

    
    return sum(dists)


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