import sys
from collections import defaultdict, deque

lines = [line for line in sys.stdin.read().splitlines()]

neighbors = defaultdict(list)

nodes = set()
for line in lines:
    fr, tos = line.split("-")
    tos = tos.split(",")
    nodes.add(fr)

    neighbors[fr] += tos
    for to in tos:
        neighbors[to].append(fr)
        nodes.add(to)


def bfs(s):
    vis = {s}
    q = deque([(s, 0)])
    dsts = {s: 0}

    while q:
        top, d = q.popleft()

        for n in neighbors[top]:
            if n not in vis:
                vis.add(n)
                dsts[n] = d + 1
                q.append((n, d + 1))

    return dsts


corners = []
for k, v in neighbors.items():
    if len(v) == 2:
        corners += [k]

corner_dsts = {}
for corner in corners:
    dsts = bfs(corner)
    corner_dsts[corner] = dsts

print(min(nodes, key=lambda n: max(corner_dsts[c][n] for c in corners)))


N = int(len(nodes) ** 0.5)
A = corners[0]
B, C = [c for c in corners if c != A and corner_dsts[A][c] == N - 1]

# top left, top right, bottom left
dstA = corner_dsts[A]
dstB = corner_dsts[B]
dstC = corner_dsts[C]

coords = {}
for n in nodes:
    # dstA[n] = x + y
    # dstB[n] = (N - 1 - x) + y
    # dstC[n] = x + (N - 1 - y)
    x = (dstA[n] - dstB[n] + N - 1) // 2
    y = (dstA[n] - dstC[n] + N - 1) // 2
    coords[n] = (x, y)


targets = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

transforms = [
    lambda x, y: (x, y),
    lambda x, y: (-y, x),
    lambda x, y: (-x, -y),
    lambda x, y: (y, -x),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, -x),
]

for transform in transforms:
    x, y = transform(*coords["1"])
    tx = targets["1"][0] - x
    ty = targets["1"][1] - y

    valid = True
    for n, target in targets.items():
        x, y = transform(*coords[n])
        x += tx
        y += ty

        if (x, y) != target:
            valid = False
            break

    if valid:
        x, y = transform(*coords["2026"])
        print(f"{x + tx},{y + ty}")
        break
