import sys

lines = [line for line in sys.stdin.read().splitlines()]

acc = 2026


for line in lines:
    if "if" in line:
        line += " else acc"

    line = line[len("acc =") :]
    acc = eval(line)

print(acc)


def merge(intervals):
    intervals.sort()
    new_intervals = []

    for lo, hi in intervals:
        if new_intervals:
            prev = new_intervals[-1]
            if lo <= prev[1] + 1:
                new_intervals[-1] = (prev[0], max(prev[1], hi))
                continue

        new_intervals.append((lo, hi))

    return new_intervals


def search(intervals, line):
    res = []

    expr = line[len("acc = ") :]
    conditional = " if " in expr

    if conditional:
        expr, cond = expr.split(" if ")
        op = "<" if "<" in cond else ">"
        bound = int(cond.split(op)[1])

    if expr.startswith("acc + "):
        kind = "add"
        n = int(expr[len("acc + ") :])
    else:
        kind = "sub"
        n = int(expr.split(" - ")[0])

    for lo, hi in intervals:
        if not conditional:
            if kind == "add":
                # nxt = prev + n
                res.append((lo - n, hi - n))
            else:
                # nxt = n - prev
                res.append((n - hi, n - lo))

            continue

        # cond is true
        if kind == "add":
            # acc = prev + n
            a, b = lo - n, hi - n
        else:
            # acc = n - prev
            a, b = n - hi, n - lo

        if op == "<":
            b = min(b, bound - 1)
        else:
            a = max(a, bound + 1)

        if a <= b:
            res.append((a, b))

        # cond is false
        a, b = lo, hi
        if op == "<":
            a = max(a, bound)
        else:
            b = min(b, bound)

        if a <= b:
            res.append((a, b))

    return merge(res)


intervals = [(2026, 2026)]

for line in reversed(lines):
    intervals = search(intervals, line)
    # print(line, len(intervals))

tot = 0
for lo, hi in intervals:
    tot += hi - lo + 1

print(tot)
