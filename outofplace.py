import sys

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="outofplace"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    n = int(input())
    cows = list(int(input()) for i in range(n))
    sorted_cows = sorted(cows)
    misordered = 0
    for i in range(n):
        if cows[i] != sorted_cows[i]:
            misordered += 1
    print(misordered - 1)



def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
