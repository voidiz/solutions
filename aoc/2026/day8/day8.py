import math
import sys

lines = [line for line in sys.stdin.read().splitlines()]

seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])

s = seed

i = 0
while len(s) < start + length:
    s += s[i : i * 2 + 1][::-1]
    i += 1

print(s[start - 1 : start + length - 1])


def step_length(step):
    return len(seed) + step * (step + 1) // 2


def get_step(i):
    step = math.isqrt(i - len(seed))

    while i >= step_length(step):
        step += 1

    return step


def get_letter(i):
    if i < len(seed):
        return seed[i]

    step = get_step(i)
    l = step_length(step)

    # recurse on the index that the letter at i was copied from
    offset = l - i - 1
    return get_letter(step + offset - 1)


offset = 100000000000000
s = ""
for i in range(start + offset - 1, start + offset + length - 1):
    s += get_letter(i)

print(s)
