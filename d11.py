from pathlib import Path


def do1(data: list[str]):
    acc = 2026
    for line in data:
        cond = True
        if "if" in line:
            op = line.split(" if ")[1].split(" ")[1]
            num = int(line.split(" if ")[1].split(" ")[2])
            if op == ">" and not acc > num:
                cond = False
            elif op == "<" and not acc < num:
                cond = False
        if not cond:
            continue
        op1 = line.split("= ")[1].split(" ")[0]
        op2 = line.split("= ")[1].split(" ")[1]
        op3 = line.split("= ")[1].split(" ")[2]

        if op1 == "acc":
            if op2 == "+":
                acc = acc + int(op3)
            else:
                acc = acc - int(op3)
        else:
            if op2 == "+":
                acc = int(op1) + acc
            else:
                acc = int(op1) - acc
    print(acc)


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
