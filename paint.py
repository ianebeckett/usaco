import sys
from typing import List

def set_io(file_name="paint"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    def is_overlapping(a: List[int], b: List[int]):
        return (
            a[0] <= b[0] and
            b[0] < a[1] and
            a[1] <= b[1]
        ) or (
            b[0] <= a[0] and
            a[0] < b[1] and
            b[1] <= a[1]
        )
    
    def is_shadowing(a: List[int], b: List[int]):
        return (
            a[0] <= b[0] and
            b[1] <= a[1]
        )

    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    if is_overlapping(a, b):
        print(max([abs(b[1] - a[0]), abs(a[1] - b[0])]))
    elif is_shadowing(a, b):
        print(a[1] - a[0])
    elif is_shadowing(b,a):
        print(b[1] - b[0])
    else:
        print(a[1] - a[0] + b[1] - b[0])


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
