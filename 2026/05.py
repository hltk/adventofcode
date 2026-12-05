# Inspired by: https://www.reddit.com/r/adventofcode/s/8zAKL5eBfV

from aocd import data
import re


def f(x):
    for c in data.split():
        match [*c][1:-1]:
            case (a,):
                yield x * 10 + int(a)
            case "*", a:
                yield x * int(a)
            case "/", a:
                yield x // int(a)
            case a, "-", ">", b:
                yield int(str(x).replace(a, b))
            case "o", *_:
                yield int(oct(x)[2:])
            case "b", *_:
                yield x // 10


xs = {0}
for t in range(100):
    xs |= {y for x in xs for y in f(x) if y <= 9999}

    if t in (2, 99):
        print(sum(xs))
