import sys
from collections import Counter

def set_io(file_name="blocks"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass

def solve():

    n = int(input().strip())

    needed = Counter()
    for _ in range(n):
        front, back = input().split()

        front_counts = Counter(front)
        back_counts = Counter(back)

        needed += (front_counts | back_counts)

    for i in range(26):
        letter = chr(ord('a') + i)
        print(needed[letter])        

def main() -> None:
    set_io()
    solve()

if __name__ == "__main__":
    main()
