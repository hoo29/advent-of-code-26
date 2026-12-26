from pathlib import Path


def do1(data: list[str]):
    password = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1]) - 1
    plen = int(data[2].split(": ")[1])
    fin = start + plen

    n = 0
    while len(password) < fin:
        password += password[n:2*n + 1][::-1]
        n += 1

    print(password[start:fin])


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
