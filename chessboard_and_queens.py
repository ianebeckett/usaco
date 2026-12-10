import sys

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name=""):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass

def is_safe_row(r, c, queen):
    return queen[0] != r

def is_safe_col(r, c, queen):
    return queen[1] != c

def is_safe_diag(r, c, queen):
    dirs = [[-1,-1], [-1,1], [1,-1], [1,1]]
    for dir in dirs:
        for d in range(1, 8):
            if (
                r + dir[0] * d == queen[0] and
                c + dir[1] * d == queen[1]
            ):
                return False
    return True

def is_occupied(board, r, c):
    return board[r][c] == '*'

def is_safe(queens, board, r, c) -> bool:
    return all (
        is_safe_row(r, c, queen)
        and is_safe_col(r, c, queen)
        and is_safe_diag(r, c, queen)
        for queen in queens
        ) and not is_occupied(board, r, c)

def num_queen_arrangements(queens: list[list[int]], board: list[str]) -> int:
    if len(queens) == 8:
        return 1
    
    count = 0
    r = len(queens)
    for c in range(8):
        if is_safe(queens, board, r, c):
            count += num_queen_arrangements([*queens, [r,c]], board)
    return count


def solve():
    board = [input() for row in range(8)]
    print(num_queen_arrangements([], board))


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
