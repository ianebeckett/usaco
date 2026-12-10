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
    n = int(input())
    intervals = [
        list(map(int, input().split()))
        for _ in range(n)
    ]
    num_lifeguards = defaultdict(int)
    for i in range(len(intervals)):
        if interval
        for time in range(interval[0], interval[1]):
            num_lifeguards[time] += 1

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
