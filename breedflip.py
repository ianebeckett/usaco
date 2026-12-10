import sys

def set_io(file_name="breedflip"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    n = int(input())
    s = input()
    t = input()

    prev_same = True
    flips = 0
    for i in range(n):
        if prev_same and s[i] != t[i]:
            flips += 1
            prev_same = False
        if s[i] == t[i]:
            prev_same = True
    print(flips)


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
