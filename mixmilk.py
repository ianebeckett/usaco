import sys
from collections import defaultdict, deque
from heapq import heappop, heappush
from math import gcd, inf
import math

# Increase recursion depth for deep DFS
sys.setrecursionlimit(2000)


# Constants
INF = int(1e9)
LINF = int(1e18)
MOD = int(1e9 + 7)  # Change as needed (e.g., 998244353)
EPS = 1e-9


def set_io(file_name="mixmilk"):
    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

class Bottle:
    def __init__(self, capacity: int, milk: int):
        self.c = capacity
        self.m = milk

def pour(a: Bottle, b: Bottle):
    d = min(a.m, b.c-b.m)
    a.m -= d
    b.m += d

def solve():
    bottles = [Bottle(*map(int, input().split())) for _ in range(3)]
    for i in range(100):
        pour(bottles[i%len(bottles)], bottles[(i+1)%len(bottles)])
    for i in range(len(bottles)):
        print(bottles[i].m)

def main():
    set_io()
    solve()

if __name__ == "__main__":
    main()
