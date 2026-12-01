from aocd import data
from collections import Counter

data = data.splitlines()


x, y, z = list(x for x, _ in Counter(data).most_common(3))

print(int(x) * int(y) * int(z))


x, y, z = [x for x, _ in sorted(Counter(data).items(), key=lambda x: x[1])][:3]

print(int(x) * int(y) * int(z))
