import sys
import math

def solve():
    N = int(input().strip())
    max_dist: float = 0
    x: list[int] = [int(i) for i in input().split()]
    y: list[int] = [int(i) for i in input().split()]
    for i in range(N):
        for j in range(N):
            if i == j: continue
            max_dist = max(max_dist, math.dist( (x[i], y[i]), (x[j], y[j]) )) print(int(pow(max_dist, 2)))

def main():
    solve()


if __name__ == "__main__":
    main()
