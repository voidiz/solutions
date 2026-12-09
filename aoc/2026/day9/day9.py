import sys
from collections import defaultdict

from z3 import Bool, If, Int, Not, Or, Solver, Sum, is_true, sat

lines = [line for line in sys.stdin.read().splitlines()]

W = len(lines[0])
H = len(lines)


D = "down"
L = "left"
R = "right"
U = "up"

TRACE_DIR = {
    "|": {U, D},
    "-": {L, R},
    "F": {D, R},
    "7": {D, L},
    "L": {U, R},
    "J": {U, L},
}

TRACES = list(TRACE_DIR.keys())

OPPOSITE = {
    U: D,
    D: U,
    L: R,
    R: L,
}

DELTAS = {
    U: (0, -1),
    D: (0, 1),
    L: (-1, 0),
    R: (1, 0),
}

DIRS = list(DELTAS.keys())

BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def print_time(x, y):
    c = g[x, y]
    return BASE_TIMES[c] * (y + 1 + x * 1000)


g = {}
for y, line in enumerate(lines):
    for x, trace in enumerate(line):
        g[x, y] = trace


def can_connect(x, y, dir):
    c = g[x, y]
    if c == "#":
        return "no"

    if c != ".":
        if dir in TRACE_DIR[c]:
            return "yes"

        return "no"

    # check if we can connect with any trace shape regardless of what "." is
    trace_cons = [dir in dirs for dirs in TRACE_DIR.values()]

    if all(trace_cons):
        return "yes"

    if not any(trace_cons):
        return "no"

    return "unknown"


def find_candidates(x, y):
    if g[x, y] != ".":
        return []

    cands = []
    for symbol, dirs in TRACE_DIR.items():
        valid = True
        for dir, (dx, dy) in DELTAS.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) not in g:
                status = "no"
            else:
                status = can_connect(nx, ny, OPPOSITE[dir])

            if dir in dirs and status == "no":
                valid = False
                break

            if dir not in dirs and status == "yes":
                valid = False
                break

        if valid:
            cands.append(symbol)

    return cands


def print_board():
    s = ""
    for y in range(H):
        for x in range(W):
            s += g[x, y]

        s += "\n"

    print(s)


changed = True
while changed:
    changed = False

    for y in range(H):
        for x in range(W):
            cands = find_candidates(x, y)
            if len(cands) == 1:
                g[x, y] = cands[0]
                changed = True


p1 = 0
for y in range(H):
    for x in range(W):
        if g[x, y] in TRACES:
            p1 += print_time(x, y)
print(p1)
# print_board()


traces = set()
for coords, trace in g.items():
    if trace != "#":
        traces.add(coords)

solver = Solver()
edges = defaultdict(dict)

for trace in traces:
    for dir in DIRS:
        edges[trace][dir] = Bool(f"e_{trace}_{dir}")

# every trace has two connections
for trace in traces:
    connections = []
    for dir in DIRS:
        connections.append(If(edges[trace][dir], 1, 0))

    solver.add(Sum(connections) == 2)

# existing traces
for trace in traces:
    c = g[trace]
    if c == ".":
        continue

    outgoing = TRACE_DIR[c]
    for dir in outgoing:
        solver.add(edges[trace][dir] == True)

# cannot connect into a wall
for trace in traces:
    x, y = trace
    for dir, (dx, dy) in DELTAS.items():
        n = (x + dx, y + dy)

        if n not in traces:
            solver.add(Not(edges[trace][dir]))
            continue

        solver.add(edges[trace][dir] == edges[n][OPPOSITE[dir]])


# one loop
start = next(iter(traces))
dists = {}
for trace in traces:
    dists[trace] = Int(f"d_{trace}")

solver.add(dists[start] == 0)

for trace in traces:
    if trace == start:
        continue

    x, y = trace
    shorter = []
    for dir, (dx, dy) in DELTAS.items():
        n = (x + dx, y + dy)
        if n not in traces:
            continue

        shorter.append(If(edges[trace][dir], dists[n] < dists[trace], False))

    solver.add(Or(*shorter))


assert solver.check() == sat
model = solver.model()

p2 = 0
s = ""
for y in range(H):
    for x in range(W):
        trace = (x, y)
        if trace not in traces:
            s += "#"
            continue

        # find outgoing dirs so we can determine which trace is at x, y
        outgoing = set()
        for dir in DIRS:
            value = model.eval(edges[trace][dir])
            if is_true(value):
                outgoing.add(dir)

        for c, dirs in TRACE_DIR.items():
            if dirs == outgoing:
                break

        s += c
        p2 += BASE_TIMES[c] * (1 + y + 1000 * x)

    s += "\n"

print(p2)
# print(s)
