from collections import defaultdict
from functools import cache
from pathlib import Path
from math import isqrt


def count_reachable(graph: dict[int, set[int]], start: int, max_depth: int) -> int:
    seen = {start}
    current = {start}
    for _ in range(max_depth):
        neighbours = set()
        for node in current:
            neighbours |= graph[node]
        current = neighbours - seen
        seen |= current
    return len(seen)


def do1(data: list[str]):
    g = defaultdict(set)
    for line in data:
        parts = line.split("-")
        source = int(parts[0])
        nodes = [int(x) for x in parts[1].split(",")]
        for n in nodes:
            g[source].add(n)
            g[n].add(source)
    size = isqrt(len(g))
    max_count = -1
    max_pos = -1
    for k in g.keys():
        ans = count_reachable(g, k, size - 1)
        if ans > max_count:
            max_count = ans
            max_pos = k
    print(max_pos)


def do2(data: list[str]):
    print("done")


def wrapper():
    test = False
    ext = "test" if test else ""

    with open(f"./data/{Path(__file__).stem}{ext}")as f:
        data = f.readlines()
    data = [x.rstrip() for x in data]

    do1(data)


if __name__ == '__main__':
    wrapper()
