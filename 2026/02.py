from aocd import data
from functools import reduce


S = "roygbv"


data = ["roygbv".index(c) for c in data]

print(reduce(lambda i, c: i + 6 - (i - c) % 6, data, 0))


i = 0

for _ in [*data]:
    i += 6
    while i % 6 not in data:
        i -= 1
    data.remove(i % 6)


print(i)
