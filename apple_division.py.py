import sys

# Increase recursion depth for deep DFS
sys.setrecursionlimit(2000)

def set_io(file_name=""):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    n = int(input())
    weights = list(map(int, input().split()))

    def recurse_apples(i: int, sum_a: int, sum_b: int):
        if i == n:
            return abs(sum_a - sum_b)

        return min(
            recurse_apples(i+1, sum_a + weights[i], sum_b),
            recurse_apples(i+1, sum_a, sum_b + weights[i])
        )

    print(recurse_apples(0,0,0))

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
