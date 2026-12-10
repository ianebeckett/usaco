import sys
from typing import List

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name=""):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass

def is_reserved(cell: str):
    return cell == '*'

def is_on_board(row, col):
    return (
        0 <= row < 8 and
        0 <= col < 8)

def is_safe(board, row, col, queens):
    dirs = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
    for dr, dc in dirs:
        for dist in range(1, 8):
            row_pos = row + (dist * dr)
            col_pos = col + (dist * dc)
            if not is_on_board(row_pos, col_pos): continue
            if col_pos < len(queens) and queens[col_pos] == row_pos:
                return False
    return True

def queen_placements(board: List[str], queens: List[int]) -> int:
    if len(queens) == 8:
        return 1

    col = len(queens)

    n_solutions = 0
    for row in range(8):
        if is_reserved(board[row][col]): continue
        if is_safe(board, row, col, queens):
            n_solutions += queen_placements(board, [*queens, row])
    return n_solutions

def solve():
    board = [input() for row in range(8)]
    soln = queen_placements(board, [])
    print(soln)


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
