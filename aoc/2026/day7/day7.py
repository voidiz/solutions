import re
import sys

from sympy import Eq, Symbol, linsolve

lines = [line for line in sys.stdin.read().splitlines()]

locs = {}
eqs = []


# print("digraph G {")
for line in lines:
    tar = line.split(" ")[0]
    rel = line.split(" ")[-1]
    if "is at" in line:
        x, y = map(int, re.findall(r"-?\d+", line))
        locs[tar] = ("at", x, y)
        eqs += [Eq(Symbol(tar + "_x"), x), Eq(Symbol(tar + "_y"), y)]
    elif "is between" in line:
        *_, fr, _, to = line.split(" ")
        locs[tar] = ("between", fr, to)
        eqs += [
            Eq(
                Symbol(tar + "_x"),
                Symbol(fr + "_x")
                + (Symbol(to + "_x") - Symbol(fr + "_x")) / 2,
            ),
            Eq(
                Symbol(tar + "_y"),
                Symbol(fr + "_y")
                + (Symbol(to + "_y") - Symbol(fr + "_y")) / 2,
            ),
        ]
        # print(f"{tar} -> {fr}")
        # print(f"{tar} -> {to}")
    elif "from" in line:
        x, y = map(int, re.findall(r"-?\d+", line))
        locs[tar] = ("from", x, y, rel)
        eqs += [
            Eq(Symbol(tar + "_x"), Symbol(rel + "_x") + x),
            Eq(Symbol(tar + "_y"), Symbol(rel + "_y") + y),
        ]
        # print(f"{tar} -> {rel}")
    else:
        raise ValueError("wow")
# print("}")


def dfs(top):
    n, a, b, *rest = locs[top]

    if n == "at":
        return a, b

    if n == "between":
        x1, y1 = dfs(a)
        x2, y2 = dfs(b)

        return x1 + (x2 - x1) // 2, y1 + (y2 - y1) // 2

    if n == "from":
        x, y = dfs(rest[0])
        return a + x, b + y

    raise ValueError("wow")


print(",".join(map(str, dfs("SHOVEL"))))


symbols = set()
for eq in eqs:
    for s in eq.free_symbols:
        symbols.add(s)

symbols = list(symbols)

xi = symbols.index(Symbol("X_x"))
yi = symbols.index(Symbol("X_y"))

solution = next(iter(linsolve(eqs, list(symbols))))
print(f"{solution[xi]},{solution[yi]}")
