import sys

def set_io(file_name="shell"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def swap(s, a, b):
    for j in range(len(s)):
        if s[j] == a:
            s[j] = b
        elif s[j] == b:
            s[j] = a

def solve():
    n = int(sys.stdin.readline().strip())
    shell_pos = [1, 2, 3]
    correct_guesses = [0, 0, 0]
    for i in range(n):
        a, b, g = map(int, sys.stdin.readline().split())
        swap(shell_pos, a, b)
        # print("guess:", g, ", shell_pos:", shell_pos)
        for j in range(len(shell_pos)):
            if g == shell_pos[j]:
                correct_guesses[j] += 1
    print(max(correct_guesses))

def main():
    set_io()
    solve()

if __name__ == "__main__":
    main()
