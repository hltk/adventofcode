from aocd import data
from collections import Counter
from math import prod


s = [int(x) for x, y in Counter(data.splitlines()).most_common()]

print(prod(s[:3]))
print(prod(s[-3:]))
