from aocd import data
from parse import parse
from collections import defaultdict
import z3

dv = defaultdict(lambda: (z3.FreshReal(), z3.FreshReal()))
s = z3.Solver()

for r in data.splitlines():
    if res := parse("{} is at {:d},{:d}", r):
        a, x, y = res
        s.add(dv[a][0] == x, dv[a][1] == y)
    elif res := parse("{} is {:d},{:d} from {}", r):
        a, x, y, b = res
        s.add(dv[a][0] == dv[b][0] + x, dv[a][1] == dv[b][1] + y)
    elif res := parse("{} is between {} and {}", r):
        a, b, c = res
        s.add(
            dv[a][0] * 2 == dv[b][0] + dv[c][0],
            dv[a][1] * 2 == dv[b][1] + dv[c][1],
        )


s.check()
m = s.model()

for k in ("SHOVEL", "X"):
    z = dv[k]
    print(f"{m[z[0]]},{m[z[1]]}")
