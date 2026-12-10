import sys
from collections import defaultdict

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name=""):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    a = defaultdict(int)
    n = int(input())

    for _ in range(n):
        command = list(map(int, sys.stdin.readline().split()))
        query = command[0]
        k = command[1]
        v = 0
        if len(command) == 3:
            v = command[2]

        if query == 0:
            a[k] = v
        else:
            sys.stdout.write(str(a[k]) + "\n")


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
