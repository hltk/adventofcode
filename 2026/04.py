from aocd import data


def f(b):
    n = len(b)

    return next(
        k for k in range(1, n + 1) if all(len({*b[i::k]} - {"?"}) < 2 for i in range(k))
    )


print(sum(f(b) for b in data.splitlines()))
print(f(data.replace("\n", "")))
