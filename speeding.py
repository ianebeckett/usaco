import sys

# Increase recursion depth for deep DFS
sys.setrecursionlimit(2000)

def set_io(file_name="speeding"):
    pass

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def solve():
    n, m = map(int, input().split())
    mi, limit = [0] * n, [0] * n
    pos = 0
    for i in range(n):
        distance, limit[i] = map(int, input().split())
        pos += distance
        mi[i] = pos
    max_over = 0
    pos = 0
    i = 0
    for _ in range(m):
        travel, speed = map(int, input().split())
        for _ in range(travel):
            max_over = max(max_over, speed - limit[i])
            pos += 1
            if pos >= mi[i]:
                i += 1
    print(max_over)

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
