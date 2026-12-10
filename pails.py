import sys

def set_io(file_name="pails"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass

def solve():
    X, Y, M = map(int, input().split())
    max_fill = 0
    for a in range(M):
        for b in range(M):
            fill = a*X + b*Y
            if fill > M:
                break
            # print(f"{a} * {X} + {b} * {Y} = {fill}")
            max_fill = max(max_fill, fill)
    print(max_fill)


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
