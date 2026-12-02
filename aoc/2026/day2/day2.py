import sys

lines = [line for line in sys.stdin.read().splitlines()]
pattern = "roygbv"
l = lines[0]


def calc(prev_i, c):
    new_i = pattern.index(c)

    if new_i <= prev_i:
        return new_i, len(pattern) - prev_i + new_i
    else:
        return new_i, new_i - prev_i


def srt(v):
    return {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}[v]


def solve(seq):
    tot = 0
    prev_i = 0
    for c in seq:
        prev_i, part = calc(prev_i, c)
        tot += part

    return tot


print("Part 1:", solve(l))
print("Part 2:", solve(sorted(l, key=srt)))
