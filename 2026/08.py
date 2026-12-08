from aocd import data
from parse import parse

p, c, n = parse("Seed: {}\nPassword start: {:d}\nPassword length: {:d}", data)


def f(i):
    if i <= len(p):
        return p[i - 1]

    s, k = len(p), 0
    while s < i:
        k += 1
        s += k

    return f(s + k - i)


for z in (0, 10**14):
    print("".join(f(z + c + i) for i in range(n)))
