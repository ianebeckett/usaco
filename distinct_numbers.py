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
    print(len(set(input().split())))


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
