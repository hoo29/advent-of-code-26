from pathlib import Path


def do1(data: list[str]):
    g = [list(x) for x in data]
    changed = True

    cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    ans = 0
    while changed:
        changed = False
        ans = 0
        for y in range(len(g)):
            for x in range(len(g[0])):
                if g[y][x] in cost:
                    ans += cost[g[y][x]] * (1 + y + 1000 * x)
                if g[y][x] != ".":
                    continue

                up = g[y - 1][x] if y > 0 else "#"
                down = g[y + 1][x] if y < len(g) - 1 else "#"
                left = g[y][x - 1] if x > 0 else "#"
                right = g[y][x + 1] if x < len(g[0]) - 1 else "#"

                must = ""
                if up in "|F7":
                    must += "U"
                if down in "|LJ":
                    must += "D"
                if left in "-FL":
                    must += "L"
                if right in "-7J":
                    must += "R"

                can = ""
                if up in "|F7.":
                    can += "U"
                if down in "|LJ.":
                    can += "D"
                if left in "-FL.":
                    can += "L"
                if right in "-7J.":
                    can += "R"

                if len(must) == 2:
                    c = must
                elif len(can) == 2:
                    c = can
                else:
                    continue

                if c == "UD":
                    g[y][x] = "|"
                elif c == "LR":
                    g[y][x] = "-"
                elif c == "DR":
                    g[y][x] = "F"
                elif c == "DL":
                    g[y][x] = "7"
                elif c == "UR":
                    g[y][x] = "L"
                elif c == "UL":
                    g[y][x] = "J"
                changed = True
    print(ans)
    print("done")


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
