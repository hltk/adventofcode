from aocd import data


p = list("roygbv")

i = 0

for c in data:
    i += 1
    while p[i % len(p)] != c:
        i += 1

print(i)
