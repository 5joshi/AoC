from utils import *

YEAR, DAY = ints(__file__)
inp = get_data(year=YEAR, day=DAY)

def solve1(d):
    _, seed, _, _, start, _, _, length = words_and_ints(d)
    curr = 1
    while len(seed) < (start + length):
        seed += seed[curr-1:(curr*2)-1][::-1]
        curr += 1

        print(seed)
    
    return seed[start-1:start+length-1]

def letter(seed, pos):
    while pos >= len(seed):
        idx = pos - len(seed)
        n = (math.isqrt(8 * idx + 1) - 1) // 2 + 1
        offset = idx - (n - 1) * n // 2
        pos = 2 * n - 2 - offset
    return seed[pos]

def solve2(d):
    _, seed, _, _, start, _, _, length = words_and_ints(d)
    start += 100000000000000
    return "".join(letter(seed, p) for p in range(start - 1, start - 1 + length))


s = """
Seed: abcde
Password start: 60
Password length: 8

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