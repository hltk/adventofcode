from aocd import data


acc = 2026

for d in data.splitlines():
    match d.split():
        case "acc", "=", a, op, b, "if", c, cmp, d:
            if eval(f"{c} {cmp} {d}"):
                acc = eval(f"{a} {op} {b}")
        case "acc", "=", a, op, b:
            acc = eval(f"{a} {op} {b}")

print(acc)
