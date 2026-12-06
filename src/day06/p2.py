import networkx as nx
import math
from sympy import symbols, Eq, solve

data = open("input.txt").read().split()

network = nx.Graph()

for line in data:
    start, dest = line.split("-")
    for node in dest.split(","):
        network.add_edge(start, node)

corners = [n for n in network.nodes() if network.degree(n) == 2]
width = int(math.sqrt(len(network.nodes())))


def walk_border(prev, node):
    path = [prev, node]
    while len(path) < width:
        nxt = [n for n in network.neighbors(path[-1]) if network.degree(n) <= 3 and n != path[-2]]
        path.append(nxt[0])
    return path


corner = corners[0]
first, second = sorted(network.neighbors(corner))
top = walk_border(corner, first)
left = walk_border(corner, second)

graph = [[None] * width for _ in range(width)]
graph[0] = top
for r in range(width):
    graph[r][0] = left[r]

for r in range(1, width):
    for c in range(1, width):
        above = graph[r - 1][c]
        left = graph[r][c - 1]
        diagonal = graph[r - 1][c - 1]
        candidates = set(network.neighbors(above)) & set(network.neighbors(left))
        candidates.discard(diagonal)
        [graph[r][c]] = candidates

points = {}
to_find = ["1", "2", "3", "2026"]
for i, row in enumerate(graph):
    for x in to_find:
        if x in row:
            points[x] = (row.index(x), i)

p1 = points["1"]
p2 = points["2"]
p3 = points["3"]
p2026 = points["2026"]

a, b, c, d, e, f = symbols('a b c d e f')
equations = [
    Eq(a*p1[0] + b*p1[1] + c, 47),
    Eq(a*p2[0] + b*p2[1] + c, 29),
    Eq(a*p3[0] + b*p3[1] + c, 56),

    Eq(d*p1[0] + e*p1[1] + f, 30),
    Eq(d*p2[0] + e*p2[1] + f, 59),
    Eq(d*p3[0] + e*p3[1] + f, 35),
]

solution = solve(equations, (a, b, c, d, e, f))
x = solution[a]*p2026[0] + solution[b]*p2026[1] + solution[c]
y = solution[d]*p2026[0] + solution[e]*p2026[1] + solution[f]
print(f"{x},{y}")
