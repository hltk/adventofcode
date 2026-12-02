from aocd import data
from collections import Counter


p = list("roygbv")

i = 0

for c in data:
    i += 1
    while p[i % len(p)] != c:
        i += 1

print(i)


d = Counter(data)
i = 0

for _ in data:
    c = p[i % len(p)]
    j = 0
    while d[p[(i - j + len(p)) % len(p)]] == 0:
        j += 1
    d[p[(i - j + len(p)) % len(p)]] -= 1
    i += 6 - j

print(i)
