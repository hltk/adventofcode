from aocd import data
import re


def f(x):
    for c in data.split():
        if c == "[oct]":
            yield int(oct(x)[2:])
        if c == "[bksp]":
            yield int(str(x)[:-1] or "0")
        if match := re.search(r"\[(\d+)->(\d+)\]", c):
            yield int(str(x).replace(match.group(1), match.group(2)))
        if match := re.search(r"\[/(\d+)\]", c):
            yield x // int(match.group(1))
        if match := re.search(r"\[\*(\d+)\]", c):
            yield x * int(match.group(1))
        if match := re.search(r"\[(\d+)\]", c):
            yield int(str(x) + match.group(1))


xs = {0}
for t in range(100):
    xs |= {y for x in xs for y in f(x) if y <= 9999}

    if t in (2, 99):
        print(sum(xs))
