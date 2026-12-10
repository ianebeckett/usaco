import sys

INF = 10**18

def set_io(file_name="cbarn"):
   
    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def solve():
    n = int(input())
    r = [int(input()) for _ in range(n)]
    min_cow_x_dist = INF
    for start in range(n):
        dist = [(start + j) % n for j in range(n)]
        cow_x_dist = sum([r[i] * dist[i] for i in range(n)])
        min_cow_x_dist = min(min_cow_x_dist, cow_x_dist)
    print(min_cow_x_dist)

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
