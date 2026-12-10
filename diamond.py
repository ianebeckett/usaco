import sys

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="diamond"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

def solve():
    N, K = map(int, input().split())
    diamonds = [int(input()) for _ in range(N)]
    max_diamonds = 0
    for low in set(diamonds):
        similar = list(filter(lambda w: 0 <= w - low <= K, diamonds))
        max_diamonds = max(max_diamonds, len(similar))
        # print(f"{low} has similar: {similar}")
    print(max_diamonds)

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
