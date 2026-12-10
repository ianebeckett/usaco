import sys
from collections import defaultdict

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="factory"):
    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def solve():
    n = int(input())

    adj = defaultdict(list)
    for _ in range(n-1):
        line = list(map(int, input().split()))
        u, vs = line[0], line[1:]
        if u in adj:
            adj[u].extend(vs)
        else:
            adj[u] = vs

    reaches = defaultdict(list)
    for root in range(1, n+1):
        visited = set()
        stack = [root]
        while len(stack):
            u = stack.pop()
            if u in visited:
                continue
            visited.add(u)
            for v in adj[u]:
                reaches[v].append(root)
                stack.append(v)
    
    print(
        min(
            filter(
                lambda k: len(reaches[k]) == n-1,
                reaches.keys()
            ),
            default=-1
        )
    )

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
