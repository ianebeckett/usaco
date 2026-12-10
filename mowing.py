import sys

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="mowing"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    n = int(input())
    dir = {'N': (0,1), 'E': (1,0), 'S': (0,-1), 'W': (-1,0)}
    x, y = 0, 0
    time, min_time = 0, INF
    visited = {}
    visited[(x,y)] = 0 
    for _ in range(n):
        line = input().split()
        D = line[0]
        S = int(line[1])
        dx, dy = dir[D][0], dir[D][1]
        for _ in range(S):
            x += dx
            y += dy
            time += 1
            if (x,y) in visited.keys():
                prev = visited[(x,y)]
                # print(f"revisited ({x},{y}) {time - prev} seconds ago")
                # print(visited)
                min_time = min(min_time, time - prev)
            visited[(x,y)] = time
    if min_time == INF:
        print(-1)
    else:
        print(min_time)


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()