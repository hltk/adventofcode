from aocd import data
from functools import reduce


data = ["roygbv".index(c) for c in data]

print(reduce(lambda i, c: i + 6 - (i - c) % 6, data, 0))
print(6 * len(data) - max(data))
