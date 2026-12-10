import sys

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="blist"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass

class Cow():
    def __init__(self, start, end, buckets):
        self.start = start
        self.end = end
        self.buckets = buckets

def solve():
    n = int(input())
    cows = []
    for i in range(n):
        cow = Cow(*[int(x) for x in input().split()])
        cows.append(cow)

    # for i in range(len(cows)):
    #     print(i, cows[i].start, cows[i].end, cows[i].buckets)

    most_buckets = 0
    for time in range(1000):
        need = 0
        for cow in cows:
            if cow.start <= time <= cow.end:
                need += cow.buckets
        most_buckets = max(most_buckets, need)
    print(most_buckets)


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
