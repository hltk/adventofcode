from aocd import data


g = data.splitlines()
n = len(g)
d = {(i, j) for i in range(n) for j in range(n) if g[i][j] == "#"}

print(
    sum(
        (i + k, j) in d and (i, j + k) in d and (i + k, j + k) in d
        for i, j in d
        for k in range(1, n)
    )
)


print(
    sum(
        (i + k, j + h) in d and (i + h, j - k) in d and (i + k + h, j + h - k) in d
        for i, j in d
        for k in range(1, n)
        for h in range(n)
    )
)
