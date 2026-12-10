from aocd import data
from parse import parse
from math import prod


def f(g):
    a = 0
    for k, v in g.items():
        if v == "@":
            q, qi = [k], 0
            d = {k: 0}
            while qi < len(q):
                i, j = q[qi]
                if g[i, j] == "S":
                    a += d[i, j]
                    break
                qi += 1
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        if (
                            abs(di) + abs(dj) == 1
                            and (i + di, j + dj) in g
                            and (i + di, j + dj) not in d
                        ):
                            d[i + di, j + dj] = d[i, j] + 1
                            q.append((i + di, j + dj))
    return a


g = [
    {
        (i, j): c
        for i, r in enumerate(g.splitlines())
        for j, c in enumerate(r)
        if c != "#"
    }
    for g in data.split("\n\n")
]

print(prod(f(g) for g in g))
