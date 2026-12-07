from collections import defaultdict

from aocd import data
import z3


g = defaultdict(set)

for c in data.splitlines():
    a, *b = c.replace("-", ",").split(",")

    for u in b:
        g[a].add(u)
        g[u].add(a)


def f(x):
    s = defaultdict(lambda: step, {x: 0})
    for step in range(1, 2 * n):
        z = {y for u in s for y in g[u] if y not in s}
        {s[u] for u in z}
    return s


n = int(len(g) ** 0.5)
d = {i: f(i) for i in g}
print(min(g.keys(), key=lambda i: max(d[i].values())))


solver = z3.Solver()
xs, ys, ux, uy = z3.Ints("xs ys ux uy")

for k in [i for i in g if len(g[i]) == 2]:
    cx, cy = z3.FreshBool() * (n - 1) + xs, z3.FreshBool() * (n - 1) + ys
    solver.add(abs(cx - ux) + abs(cy - uy) == d[k]["2026"])
    for i, (x, y) in enumerate([(47, 30), (29, 59), (56, 35)]):
        solver.add(abs(cx - x) + abs(cy - y) == d[k][f"{i + 1}"])

solver.check()
m = solver.model()
print(f"{m[ux]},{m[uy]}")
