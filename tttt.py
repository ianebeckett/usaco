import sys

def set_io(file_name="tttt"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def solve():
    board = []
    for i in range(3):
        board.append(input())

    lines = []

    for row in range(3):
        lines.append(board[row])

    for col in range(3):
        vert = []
        for row in range(3):
            vert.append(board[row][col])
        lines.append(''.join(vert))

    lines.append(''.join([board[i][i] for i in range(3)]))
    lines.append(''.join([board[i][2-i] for i in range(3)]))

    single_winners = set()
    double_winners = set()

    for s in lines:
        players = set(s)
        if len(players) == 1:
            player = list(players)[0]
            if player not in single_winners:
                single_winners.add(player)
        if len(players) == 2:
            if players not in double_winners:
                double_winners.add(tuple(players))

    print(len(single_winners))
    print(len(double_winners))


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
