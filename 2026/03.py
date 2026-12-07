from aocd import data


d = {
    j + 1j * i
    for i, r in enumerate(data.splitlines())
    for j, c in enumerate(r)
    if c == "#"
}

S = [
    (x, y)
    for x in d
    for y in d
    if x != y and x + (y - x) * 1j in d and y + (y - x) * 1j in d
]

print(len([(x, y) for x, y in S if (x - y).imag == 0]) // 2)
print(len(S) // 4)
