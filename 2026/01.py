from aocd import data
from collections import Counter
from math import prod

data = data.splitlines()


s = [int(x) for x, y in Counter(data).most_common()]
x, y, z = s[:3]

print(prod(s[:3]))
print(prod(s[-3:]))
