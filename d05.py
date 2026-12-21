from functools import cache
from pathlib import Path

import sys

sys.setrecursionlimit(20000)


@cache
def push(button: str, cur: int, count: int, buttons: tuple[str]):
    if count > 3:
        return [cur]

    if button != "":
        if button.startswith("[/"):
            cur //= int(button[2:-1])
        elif button.startswith("[*"):
            cur *= int(button[2:-1])
        elif "->" in button:
            parts = button[1:-1].split("->")
            cur = int(str(cur).replace(parts[0], parts[1]))
        elif button == "[oct]":
            cur = int(format(cur, "o"))
        elif button == "[bksp]":
            cur //= 10
        else:
            cur *= 10
            cur += int(button[1:-1])

    combos = []
    for new_button in buttons:
        if new_button == "[/0]":
            continue

        options = push(new_button, cur, count + 1, buttons)
        combos.extend(options)

    return combos


def do1(data: list[str]):
    options = push("", 0, 0, tuple(data[0].split(" ")))
    uniq = set(options)
    print(sum(uniq))
    print(push.cache_info().hits)


def push2(button: str, cur: int, buttons: list[str], seen: set[int]):

    if button != "":
        if button.startswith("[/"):
            cur //= int(button[2:-1])
        elif button.startswith("[*"):
            cur *= int(button[2:-1])
        elif "->" in button:
            parts = button[1:-1].split("->")
            cur = int(str(cur).replace(parts[0], parts[1]))
        elif button == "[oct]":
            cur = int(format(cur, "o"))
        elif button == "[bksp]":
            cur //= 10
        else:
            cur *= 10
            cur += int(button[1:-1])
        if cur >= 10000:
            return
        if cur in seen:
            return
        seen.add(cur)

    for new_button in buttons:
        if new_button == "[/0]":
            continue
        if new_button == "bksp":
            continue
        push2(new_button, cur,  buttons, seen)

    return


def do2(data: list[str]):
    seen = set()
    push2("", 0, data[0].split(" "), seen)
    print(sum(seen))


def wrapper():
    test = False
    ext = "test" if test else ""

    with open(f"./data/{Path(__file__).stem}{ext}")as f:
        data = f.readlines()
    data = [x.rstrip() for x in data]

    do2(data)


if __name__ == '__main__':
    wrapper()
