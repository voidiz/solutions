import sys
from collections import defaultdict

lines = [line for line in sys.stdin.read().splitlines()]

g = {}
xs = defaultdict(list)
ys = defaultdict(list)
for y, line in enumerate(lines):
    for x, c in enumerate(line):
        if c == "#":
            g[x, y] = c
            xs[x].append(y)
            ys[y].append(x)

sqs = 0
for x, y in g:
    for ny in xs[x]:
        if ny <= y:
            continue

        if (x + (ny - y), y) in g and (x + (ny - y), ny) in g:
            sqs += 1

print("Part 1:", sqs)

sqs = 0
for x, y in g:
    for r in range(1, len(lines)):
        for ny in xs[x + r]:
            if ny < y:
                continue

            b = ny - y
            if (x - b, y + r) in g and (x + r - b, y + r + b) in g:
                sqs += 1

print("Part 2:", sqs)
