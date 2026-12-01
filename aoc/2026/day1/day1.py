import sys
from collections import Counter

lines = [int(line) for line in sys.stdin.read().splitlines()]

c = Counter(lines)

com = c.most_common()
print("Part 1:", com[0][0] * com[1][0] * com[2][0])
print("Part 2:", com[-1][0] * com[-2][0] * com[-3][0])
