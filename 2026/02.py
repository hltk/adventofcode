from aocd import data


S = "roygbv"


data = [S.index(c) for c in data]

data = [*data]
i = 0


for c in data:
    i += 6 - (i - c) % 6

print(i)


i = 0

for _ in [*data]:
    i += 6
    while i % 6 not in data:
        i -= 1
    data.remove(i % 6)


print(i)
