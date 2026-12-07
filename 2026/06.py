from collections import defaultdict

from aocd import data
import z3


data = data.splitlines()
g = defaultdict(set)

for c in data:
    a, *b = c.replace("-", ",").split(",")

    for u in b:
        g[a].add(u)
        g[u].add(a)

n = int(len(g) ** 0.5)


def f(x):
    s = {x: 0}
    for step in range(n * 2):
        z = {y for u in s for y in g[u] if y not in s}
        s |= {y: step + 1 for y in z}
    return s


d = {i: f(i) for i in g}
print(min(g.keys(), key=lambda i: max(d[i].values())))

c = [i for i in g if len(g[i]) == 2]

xs, ys, ux, uy = z3.Ints("xs ys ux uy")
cb = z3.Bools(" ".join(f"c{i}x c{i}y" for i in range(4)))
solver = z3.Solver()

for k in range(4):
    cx = lambda i: cb[i * 2 + 0] * (n - 1) + xs
    cy = lambda i: cb[i * 2 + 1] * (n - 1) + ys
    for i, (x, y) in enumerate([(47, 30), (29, 59), (56, 35)]):
        solver.add(abs(cx(k) - x) + abs(cy(k) - y) == d[c[k]][f"{i + 1}"])
    solver.add(abs(cx(k) - ux) + abs(cy(k) - uy) == d[c[k]]["2026"])


solver.check()
m = solver.model()
print(f"{m[ux]},{m[uy]}")
