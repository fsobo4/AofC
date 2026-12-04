with open("C:/Users/fsobo/Desktop/Git/AofC/aofc/AofC.3.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

trees = set()
for r, line in enumerate(lines):
    for c, ch in enumerate(line):
        if ch == "#":
            trees.add((r, c))


def counter(torq):
    squares = 0
    for r, c in torq:
        for r2, c2 in torq:
            if r2 == r and c2 > c:
                d = c2 - c
                if (r2 + d, c2) in torq and (r2 +d, c) in torq:
                    squares += 1
    return(squares)

count = counter(trees)

def canted(torq):
    anysquare = 0
    for r, c in torq:
        for r2, c2 in torq:
            if (r, c)  != (r2, c2): 
                dr = r2 - r
                dc = c2 - c
                if (r2 + dc, c2 - dr) in torq and (r + dc, c - dr) in torq:
                    anysquare += 1
    ans = anysquare // 4
    return(ans)

cant = canted(trees)
