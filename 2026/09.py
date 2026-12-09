from aocd import data
from parse import parse

S = "|-F7LJ#."

z = {
    "|": [0, 1, 0, 1],
    "-": [1, 0, 1, 0],
    "F": [1, 1, 0, 0],
    "7": [0, 1, 1, 0],
    "L": [1, 0, 0, 1],
    "J": [0, 0, 1, 1],
    "#": [0, 0, 0, 0],
    ".": [2, 2, 2, 2],
}
d = [(0, 1), (1, 0), (0, -1), (-1, 0)]

g = data.splitlines()
n, m = len(g), len(g[0])
g = {(i, j): c for i, r in enumerate(g) for j, c in enumerate(r)}

p = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def f(g, i, j):
    def t(c):
        for k in range(4):
            b = z[c][k]
            di, dj = d[k]
            nc = g.get((i + di, j + dj), "#")
            nb = z[nc][(k + 2) % 4]
            if (b, nb) in [(True, 0), (False, 1)]:
                return 1

    o = [c for c in S[:-2] if not t(c)]
    return o[0] if len(o) == 1 and g[i, j] == "." else g[i, j]


for _ in range(20):
    for i in range(n):
        for j in range(m):
            g[i, j] = f(g, i, j)
print(
    sum(sum(p.get(g[i, j], 0) * (1 + i + 1000 * j) for j in range(m)) for i in range(n))
)
