import math
from pathlib import Path
from collections import defaultdict


def do1(data: list[str]):
    count = defaultdict(int)
    for d in data:
        num = int(d)
        count[num] += 1
    max_vals = [0, 0, 0]
    for i in range(3):
        max_val = 0
        max_count = -1
        for k, v in count.items():
            if v > max_count:
                max_val = k
                max_count = v
        max_vals[i] = max_val
        del count[max_val]
    print(math.prod(max_vals))


def do2(data: list[str]):
    count = defaultdict(int)
    for d in data:
        num = int(d)
        count[num] += 1
    max_vals = [0, 0, 0]
    for i in range(3):
        max_val = 0
        max_count = 9999999999999999
        for k, v in count.items():
            if v < max_count:
                max_val = k
                max_count = v
        max_vals[i] = max_val
        del count[max_val]
    print(math.prod(max_vals))


def wrapper():
    test = False
    ext = "test" if test else ""

    with open(f"./data/{Path(__file__).stem}{ext}")as f:
        data = f.readlines()
    data = [x.rstrip() for x in data]

    do2(data)


if __name__ == '__main__':
    wrapper()
