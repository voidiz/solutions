import sys

lines = [line for line in sys.stdin.read().splitlines()]


def solve(line):
    for l in range(1, len(line) + 1):
        valid = True

        for i in range(len(line)):
            if line[i] == "?":
                continue

            for j in range(i + l, len(line), l):
                if line[j] != "?" and line[i] != line[j]:
                    valid = False
                    break

            if not valid:
                break

        if valid:
            return l


tot = 0
for line in lines:
    tot += solve(line)

print("Part 1:", tot)
print("Part 2:", solve("".join(lines)))
