import math
import sys
from collections import defaultdict, deque
from heapq import heappop, heappush

# lines = [line for line in sys.stdin.read().splitlines()]

region_strs = sys.stdin.read().split("\n\n")

regions = []
for region in region_strs:
    lines = region.splitlines()
    g = {}
    starts = []
    shelters = set()
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == ".":
                g[x, y] = c
            elif c == "@":
                starts.append((x, y))
                g[x, y] = c
            elif c == "S":
                shelters.add((x, y))
                g[x, y] = c

    regions.append((g, starts, shelters))


def neighbors(x, y, g):
    for dx, dy in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
        nx, ny = x + dx, y + dy
        if (nx, ny) in g:
            yield nx, ny


def bfs(start, g, shelters):
    q = deque([(0, start)])
    vis = {start}

    while q:
        d, top = q.popleft()
        x, y = top

        if top in shelters:
            return d

        for n in neighbors(x, y, g):
            if n in vis:
                continue

            vis.add(n)
            q.append((d + 1, n))

    raise ValueError("not found")


p1 = 1
for i, region in enumerate(regions):
    g, starts, shelters = region
    part = 0
    for start in starts:
        # print(shelters)
        part += bfs(start, g, shelters)

    p1 *= part

print(p1)


def bfs2(g, starts, shelters):
    q = deque(shelters)
    dists = defaultdict(int)

    while q:
        x, y = q.popleft()

        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            n = (x + dx, y + dy)

            if n in g and n not in dists:
                dists[n] = dists[x, y] + 1
                q.append(n)

    def h(state):
        return max(dists[r] for r in state)

    dirs = [(-1, 0), (1, 0), (0, 1), (0, -1)]
    start = frozenset(starts)
    goal = set(shelters)
    q = [(h(start), 0, start)]
    best = defaultdict(lambda: math.inf)
    best[start] = 0

    while q:
        _, d, top = heappop(q)

        if top == goal:
            return d

        for dx, dy in dirs:
            new_pos = []

            for x, y in top:
                nx, ny = x + dx, y + dy
                n = (nx, ny)

                if n not in g:
                    new_pos.append((x, y))
                else:
                    new_pos.append(n)

            n2 = frozenset(new_pos)
            nd = d + 1

            if nd < best[n2]:
                best[n2] = nd
                heappush(q, (nd + h(n2), nd, n2))

    raise ValueError("not found")


p2 = 1
for region in regions:
    g, starts, shelters = region
    p = bfs2(g, starts, shelters)
    # print(p)
    p2 *= p

print(p2)
