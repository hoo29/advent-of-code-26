from collections import Counter, defaultdict
from pathlib import Path


def do1(data: list[str]):
    waypoints = ["r", "o", "y", "g", "b", "v"]
    program = list(data[0])
    ans = 0
    ind = 0
    for mov in program:
        if waypoints[ind] == mov:
            ans += len(waypoints)
            continue
        next_ind = waypoints.index(mov)
        if next_ind > ind:
            ans += next_ind - ind
        else:
            ans += (len(waypoints) - ind) + next_ind
        ind = next_ind
    print(ans)


def do2(data: list[str]):
    waypoints = ["r", "o", "y", "g", "b", "v"]
    prog_count = Counter(list(data[0]))

    ans = 0
    ind = 0
    while prog_count:
        furthest_pos = waypoints[ind::-1] + waypoints[:ind:-1]
        for sub_ind, ppos in enumerate(furthest_pos):
            if ppos in prog_count:
                prog_count[ppos] -= 1
                if prog_count[ppos] <= 0:
                    del prog_count[ppos]
                ans += len(waypoints) - sub_ind
                ind = waypoints.index(ppos)
                break

    print(ans)


def wrapper():
    test = False
    ext = "test" if test else ""

    with open(f"./data/{Path(__file__).stem}{ext}")as f:
        data = f.readlines()
    data = [x.rstrip() for x in data]

    do2(data)


if __name__ == '__main__':
    wrapper()
