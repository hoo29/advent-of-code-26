from pathlib import Path


def do1(data: list[str]):

    grid = [list(x) for x in data]
    max_y = len(grid)
    max_x = len(grid[0])
    ans = 0
    for y in range(max_y):
        for x in range(max_x):
            if grid[y][x] != "#":
                continue
            dists = []
            for sub_x in range(x + 1, max_x):
                if grid[y][sub_x] == "#":
                    dists.append(sub_x - x)

            for dist in dists:
                if (y + dist) >= max_y or grid[y + dist][x] != "#":
                    continue
                if grid[y + dist][x + dist] != "#":
                    continue
                ans += 1
    print(ans)


def do2(data: list[str]):
    grid = [list(x) for x in data]
    ans = 0

    max_y = len(grid)
    max_x = len(grid[0])

    # check for grid aligned
    for y in range(max_y):
        for x in range(max_x):
            if grid[y][x] != "#":
                continue
            dists = []
            for sub_x in range(x + 1, max_x):
                if grid[y][sub_x] == "#":
                    dists.append(sub_x - x)

            for dist in dists:
                if (y + dist) >= max_y or grid[y + dist][x] != "#":
                    continue
                if grid[y + dist][x + dist] != "#":
                    continue
                ans += 1

    # check for rotated
    for y in range(max_y):
        for x in range(max_x):
            if grid[y][x] != "#":
                continue
            dists = []
            # go down
            for sub_y in range(y + 1, max_y):
                # go right
                for sub_x in range(x + 1, max_x):
                    if grid[sub_y][sub_x] == "#":
                        dists.append((sub_x - x, sub_y - y, sub_x, sub_y))

            # now check the other corners
            for [dx, dy, pos_x, pos_y] in dists:
                # check down dx and left dy
                new_x = pos_x - dy
                new_y = pos_y + dx
                if new_x < 0 or new_y >= max_y or grid[new_y][new_x] != "#":
                    continue

                new_x -= dx
                new_y -= dy
                if new_x < 0 or new_y >= max_y or grid[new_y][new_x] != "#":
                    continue

                ans += 1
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
