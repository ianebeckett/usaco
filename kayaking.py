import sys
import copy

# Increase recursion depth for deep DFS
sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name=""):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass

def solve():
    n = int(input())
    w = sorted(list(map(int, input().split())))

    def sum_diff(w: list[int]) -> int:
        sum_diff = 0
        for i in range(1, len(w), 2):
            sum_diff += w[i] - w[i-1]
        return sum_diff

    min_sum_diff = INF
    for i in range(len(w)):
        for j in range(i + 1, len(w)):
            two_removed = [w[k] for k in range(len(w)) if k != i and k != j]
            diff = sum_diff(two_removed)
            min_sum_diff = min(min_sum_diff, diff)
    print(min_sum_diff)

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
