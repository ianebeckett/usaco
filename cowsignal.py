import sys

def set_io(file_name="cowsignal"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def solve():
    M, N, K = list(map(int, input().split()))
    for _ in range(M):
        line = input()
        # line = list(input)
        # line = input().split()
        # line = list(input().split())
        out = []
        for symbol in line:
            for _ in range(K):
                out.append(symbol)
        for _ in range(K):
            print(''.join(out))


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
