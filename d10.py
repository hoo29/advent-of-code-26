from collections import deque
from functools import cache
from pathlib import Path


def get_dists(g: list[list[str]], start: tuple[int, int]) -> dict[tuple[int, int], int]:
    dists = {}
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        (x, y), steps = queue.popleft()
        if g[y][x] == "S":
            dists[(x, y)] = steps
        for next_pos in [(x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)]:
            if g[next_pos[1]][next_pos[0]] == "#" or next_pos in seen:
                continue
            seen.add(next_pos)
            queue.append((next_pos, steps + 1))
    return dists


def solve_region(g: list[list[str]]) -> int:
    # robots are interchangeable so if one blocks another they can swap shelters for
    # the same total cost. means collisions can be ignored
    all_dists = []
    for y in range(len(g)):
        for x in range(len(g[0])):
            if g[y][x] == "@":
                all_dists.append(get_dists(g, (x, y)))

    @cache
    def assign(ind: int, used: frozenset[tuple[int, int]]):
        if ind == len(all_dists):
            return 0
        best = float('inf')
        for shelter, dist in all_dists[ind].items():
            if shelter in used:
                continue
            best = min(best, dist + assign(ind + 1, used | {shelter}))
        return best

    return assign(0, frozenset())


def do1(data: list[str]):
    ans = 1
    for region in "\n".join(data).strip().split("\n\n"):
        g = [list(x) for x in region.split("\n")]
        cost = solve_region(g)
        print(cost)
        ans *= cost
    print(ans)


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
