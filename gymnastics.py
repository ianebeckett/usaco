import sys
from itertools import combinations

def set_io(file_name="gymnastics"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def solve():
    k, n = map(int, input().split())
    sessions = [list(map(int, input().split())) for _ in range(k)]

    cows = [name for name in range(1, n+1)]
    cow_ranks = {}
    
    for cow in cows:
        cow_ranks[cow] = []
        for session in range(k):
            for rank in range(n):
                if sessions[session][rank] == cow:
                    cow_ranks[cow].append(rank)
    
    def less(a, b) -> bool:
        for session in range(k):
            if not cow_ranks[a][session] < cow_ranks[b][session]:
                return False
        return True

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
