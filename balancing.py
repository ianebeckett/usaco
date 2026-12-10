import sys

# Increase recursion depth for deep DFS
sys.setrecursionlimit(2000)

def set_io(file_name=""):
    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

def solve():
    N, B = map(int, input().split())
    points = []
    for _ in range(N):
        x, y = map(int, input().split())
        points.append((x,y))
    a_candidates = []
    b_candidates = []
    for x, y in points:
        a_candidates.extend([x-1, x+1])
        b_candidates.extend([y-1, y+1])

    min_max_per_quadrant = 10e9
    for a in a_candidates:
        for b in b_candidates:
            # count num cows in each quadrant
            q1, q2, q3, q4 = 0, 0, 0, 0
            for x, y in points:
                if x > a and y > b:
                    q1 += 1
                elif x < a and y > b:
                    q2 += 1
                elif x < a and y < b:
                    q3 += 1
                else:
                    q4 += 1
            max_quadrant = max(q1, q2, q3, q4)
            min_max_per_quadrant = min(min_max_per_quadrant, max_quadrant)
    print(min_max_per_quadrant)

def main():
    set_io("balancing")
    solve()


if __name__ == "__main__":
    main()
