import sys
from collections import defaultdict

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="whereami"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    n = int(input())
    s = input()
    for vision in range(1, n + 1):
        count_k_len = defaultdict(int)
        for start in range(n - vision + 1):
            count_k_len[s[start : start + vision]] += 1
        has_dupes = False
        for substring, count in count_k_len.items():
            # print(f"{substring}: {count}")
            if count != 1:
                has_dupes = True
                break
        if not has_dupes:
            print(vision)
            return
    print(n)
    return


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
