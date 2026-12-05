import itertools
import sys
from collections import deque

lines = [line for line in sys.stdin.read().splitlines()]

line = lines[0]
line = line[1:-1]
buttons = line.split("] [")


def isnum(v):
    try:
        int(v)
        return True
    except ValueError:
        return False


def solve(v: str, a: str):
    if isnum(a):
        if int(v) == 0:
            return a
        else:
            return v + a
    elif a.startswith("*"):
        return str(int(v) * int(a[1:]))
    elif a.startswith("/"):
        return str(int(v) // int(a[1:]))
    elif "->" in a:
        fr, to = a.split("->")
        return v.replace(fr, to)
    elif a == "oct":
        return str(oct(int(v))[2:])
    elif a == "bksp":
        if v == "0":
            return v
        else:
            if v[:-1] == "":
                return "0"
            else:
                return v[:-1]

    raise ValueError("hmmmmm")


s = set()
for perm in itertools.product(buttons, repeat=3):
    v = "0"
    for a in perm:
        v = solve(v, a)
    s.add(int(v))

print("Part 1:", sum(s))

vis = {0}
q = deque([0])

while q:
    v = q.popleft()

    for a in buttons:
        new_v = int(solve(str(v), a))

        if new_v > 9999:
            new_v = v

        if new_v not in vis:
            vis.add(new_v)
            q.append(new_v)

print("Part 2:", sum(vis))
