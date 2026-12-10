import sys
from itertools import combinations, permutations

def set_io(file_name="triangles"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

def has_horizontal_or_vertical_side(a, b, c):
    return any(
        i[0] == j[0] and j[1] == k[1]
        for i, j, k in permutations((a, b, c), 3)
    )

def square_area(a, b, c) -> int:
    A = max(abs(c[0] - b[0]), c[1] - b[1]) 
    B = max(abs(a[0] - c[0]), a[1] - c[1]) 
    C = max(abs(a[0] - b[0]), a[1] - b[1]) 
    sorted_sides = sorted([A, B, C])
    return int(2 * sorted_sides[0] * sorted_sides[1])

def solve():
    n = int(input())
    points = []
    for _ in range(n):
        points.append(list(map(int, input().split())))

    max_area = max(
        square_area(a, b, c)
        for a, b, c
        in filter(
            lambda verts: has_horizontal_or_vertical_side(*verts),
            combinations(points, 3)
        )
    )

    print(max_area)

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
