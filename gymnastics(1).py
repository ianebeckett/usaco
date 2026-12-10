import sys
from itertools import combinations

def set_io(file_name="gymnastics"):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    k, n = map(int, input().split())
    sessions = [list(map(int, input().split())) for _ in range(k)]

    cows = range(1, n+1)
    cow_ranks = {cow: [] for cow in cows}

    for session in sessions:
        for rank, cow in enumerate(session):
            cow_ranks[cow].append(rank)

    def less(a, b) -> bool:
        return all(
            a_rank < b_rank
            for a_rank, b_rank
            in zip(cow_ranks[a], cow_ranks[b])
        )

    print(
        len(
            list(
                filter(
                    lambda pair: less(*pair) or less(*reversed(pair)),
                    combinations(cows, 2)
                )
            )
        )
    )

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
