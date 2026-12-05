from aocd import data
import re


def f():
    for c in data.split():
        if c == "[oct]":
            yield lambda x: int(oct(x)[2:])
        if c == "[bksp]":
            yield lambda x: int(str(x)[:-1] or "0")
        if match := re.search(r"\[(\d+)->(\d+)\]", c):
            yield lambda x: int(str(x).replace(match.group(1), match.group(2)))
        if match := re.search(r"\[/(\d+)\]", c):
            yield lambda x: x // int(match.group(1))
        if match := re.search(r"\[\*(\d+)\]", c):
            yield lambda x: x * int(match.group(1))
        if match := re.search(r"\[(\d+)\]", c):
            yield lambda x: int(str(x) + match.group(1))


xs = {0}
for t in range(100):
    xs = xs | {y for g in f() for x in xs if (y := g(x)) < 10000}

    if t == 2:
        print(sum(xs))

print(sum(xs))
