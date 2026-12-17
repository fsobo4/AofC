from collections import Counter

with open("/Users/fsobo15/Desktop/Git/AofC/aofc/AofC.6.txt") as file:
    a = file.read().splitlines()
    a = [line.replace('-', ',') for line in a]
    a = [line.replace(',', ' ') for line in a]
j = [[int(x) for x in line.split()] for line in a]

counts = {}

for row in j:
    for x in row:
        if x in counts: 
            counts[x] += 1
        else:
            counts[x] = 1

k = dict(sorted(counts.items(), key=lambda pair: pair[1]))

graph = {}
for row in j:
    item, neighbors = row[0], row[1:]
    graph[item] = set(neighbors)

graph = {}
for row in j:
    item = row[0]
    for other in row[1:]:
        graph.setdefault(item, set()).add(other)
        graph.setdefault(other, set()).add(item)

Counter(len(n) for n in graph.values())

corners = [item for item, nbrs in graph.items() if len(nbrs) == 2]
start = corners[0]

top = [start]
placed = {start}

while True:
    current = top[-1]
    options = [n for n in graph[current] - placed if len(graph[n]) < 4]
    nxt = options[0]
    top.append(nxt)
    placed.add(nxt)
    if len(graph[nxt]) == 2:
        break

grid = [item for item, nbrs in graph.items() if len(nbrs) == 4]

grid = [top]
while len(placed) < len(graph):
    new_row = []
    for item in grid[-1]:
        below = (graph[item] - placed).pop()
        new_row.append(below)
    placed.update(new_row)
    grid.append(new_row)
    if len(placed) == len(graph):
        break

pos = {item: (r, c) for r, row in enumerate(grid) for c, item in enumerate(row)}
pos[1]

orientations = []
g = grid
for _ in range(4):
    orientations.append(g)
    orientations.append(flip(g))
    g = rotate(g)
pos[1]

dr = 11
dc = 20

required = {1: (47,30), 2: (29,59), 3: (56,35)}
found = None
for o in orientations:
    post = {item: (r, c) for r, row in enumerate(o) for c, item in enumerate(row)}
    dr = required[1][0] - post[1][0]
    dc = required[1][1] - post[1][1]
    shifted = {item: (r + dr, c + dc) for r, row in enumerate(o) for c, item in enumerate(row)}
    if all(shifted[item] == spot for item, spot in required.items()):
        found = o
        break
print(found is not None, dr, dc)
shifted[7]

shifted[2026]
x, y = shifted[2026]
print(f"{x}, {y}")