from aocd import data


S = "roygbv"
data = [*data]
i = 0


for c in data:
    i += 1
    while S[i % 6] != c:
        i += 1

print(i)


i = 0

for _ in [*data]:
    i += 6
    while S[i % 6] not in data:
        i -= 1
    data.remove(S[i % 6])


print(i)
