import sys
from typing import List

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="lineup"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    n_lines = int(input())
    cows = sorted([ "Bessie", "Buttercup", "Belinda", "Beatrice", "Bella", "Blue", "Betsy", "Sue" ])

    adj = {cow: [] for cow in cows}

    for _ in range(n_lines):
        line = input().split()
        u, v = line[0], line[-1]
        adj[u].append(v)
        adj[v].append(u)

    printed = {cow: False for cow in cows}

    for cow in cows:
        if printed[cow] or len(adj[cow]) > 1:
            continue
        curr = cow
        while curr:
            print(curr)
            printed[curr] = True

            next_cow = None
            for neighbor in adj[curr]:
                if not printed[neighbor]:
                    next_cow = neighbor
                    break
            curr = next_cow

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
