from pathlib import Path
from collections import deque


def do1(data: list[str]):
    known = {}
    unknown = deque()
    for line in data:
        if "is at" in line:
            parts = line.split(" is at ")
            cords = [int(x) for x in parts[1].split(",")]
            known[parts[0]] = cords
        else:
            unknown.append(line)

    while ("SHOVEL" not in known):
        el = unknown.popleft()
        char = el.split(" is ")[0]
        source_cords = ""
        if "is between" in el:
            [dest1, dest2] = el.split(" is between ")[1].split(" and ")
            if dest1 in known and dest2 in known:
                c1 = known[dest1]
                c2 = known[dest2]
                source_cords = [(c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2]
        else:

            dest = el.split(" ")[-1]
            coords = [int(x) for x in el.split(" is ")
                      [1].split(" ")[0].split(",")]
            if dest in known:
                dest_coords = known[dest]
                source_cords = [dest_coords[0] +
                                coords[0], dest_coords[1]+coords[1]]

        if source_cords:
            known[char] = source_cords
        else:
            unknown.append(el)
    print(*(int(x) for x in known["SHOVEL"]), sep=",")


def do2(data: list[str]):
    # DOES NOT WORK
    known = {}
    unknown = deque()
    for line in data:
        if "is at" in line:
            parts = line.split(" is at ")
            cords = [int(x) for x in parts[1].split(",")]
            known[parts[0]] = cords
        else:
            unknown.append(line)

    while ("X" not in known):
        print(len(unknown))
        el = unknown.popleft()
        target = ""
        source_cords = ""
        if "is between" in el:
            n1 = el.split(" ")[0]
            n2 = el.split(" is between ")[1].split(" ")[0]
            n3 = el.split(" ")[-1]
            can_solve = sum([x in known for x in [n1, n2, n3]]) >= 2
            if can_solve:
                if n2 in known and n3 in known:
                    c2, c3 = known[n2], known[n3]
                    target = n1
                    source_cords = [(c2[0] + c3[0]) / 2, (c2[1] + c3[1]) / 2]
                elif n1 in known and n2 in known:
                    c1, c2 = known[n1], known[n2]
                    target = n3
                    source_cords = [2 * c1[0] - c2[0], 2 * c1[1] - c2[1]]
                elif n1 in known and n3 in known:
                    c1, c3 = known[n1], known[n3]
                    target = n2
                    source_cords = [2 * c1[0] - c3[0], 2 * c1[1] - c3[1]]
        else:
            n1 = el.split(" ")[0]
            dx, dy = [int(x) for x in el.split(" is ")
                      [1].split(" ")[0].split(",")]
            n2 = el.split(" ")[-1]
            if n1 in known:
                target = n2
                c = known[n1]
                source_cords = [c[0] - dx, c[1] - dy]
            elif n2 in known:
                target = n1
                c = known[n2]
                source_cords = [c[0] + dx, c[1] + dy]

        if target:
            known[target] = source_cords
        else:
            unknown.append(el)
    print(*(int(x) for x in known["X"]), sep=",")


def wrapper():
    test = False
    ext = "test" if test else ""

    with open(f"./data/{Path(__file__).stem}{ext}")as f:
        data = f.readlines()
    data = [x.rstrip() for x in data]

    do2(data)


if __name__ == '__main__':
    wrapper()
