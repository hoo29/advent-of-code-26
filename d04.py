from collections import defaultdict
from pathlib import Path


def make_all_strings(cur: str, line: str, ind: int, combos: list[str]):
    if ind == len(line):
        combos.append(cur)
        return

    chars = "roygbv" if line[ind] == "?" else line[ind]

    for char in chars:
        make_all_strings(cur + char, line, ind + 1, combos)


def do1(data: list[str]):
    ans = 0
    for prog_ind, line in enumerate(data):
        print(f"{prog_ind + 1}/{len(data)}")
        q_count = sum(x == "?" for x in line)
        if q_count == len(line) or q_count == (len(line) - 1):
            ans += 1
            continue
        all_strings: list[str] = []
        make_all_strings("", line, 0, all_strings)
        shortest = 99999
        for string in all_strings:
            for i in range(1, len(string) + 1):
                if i >= shortest:
                    break
                if (string[:i] * len(string)).startswith(string):
                    shortest = i
        ans += shortest

    print(ans)


def do2(data: list[str]):
    line = "".join(data)
    for i in range(1, len(line) + 1):
        sub_str = line[:i]
        for j in range(len(sub_str), len(line)):
            if sub_str[j % len(sub_str)] != "?" and line[j] != "?" and line[j] != sub_str[j % len(sub_str)]:
                break
        else:
            print(i)
            return


def wrapper():
    test = False
    ext = "test" if test else ""

    with open(f"./data/{Path(__file__).stem}{ext}")as f:
        data = f.readlines()
    data = [x.rstrip() for x in data]

    do2(data)


if __name__ == '__main__':
    wrapper()
